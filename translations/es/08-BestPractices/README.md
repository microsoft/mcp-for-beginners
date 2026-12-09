# Mejores prácticas de desarrollo de MCP

[![Video de la lección sobre mejores prácticas de desarrollo de MCP](../../../translated_images/es/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

El video es complementario. Consulta las directrices con versiones y los ejemplos ejecutables
a continuación para conocer el protocolo actual.

## Descripción general

Crea herramientas fiables de Model Context Protocol (MCP) comprobando tres aspectos:
los mensajes entre el cliente y el servidor, el comportamiento de tu aplicación y los
servicios externos a los que llama. Que una prueba unitaria pase no demuestra por sí solo que un
cliente y un servidor puedan comunicarse ni que una implementación esté lista para producción.

Esta lección se centra en [la especificación de MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Incluye un servidor y un cliente MCP locales en Python, además de un ejercicio
opcional de fiabilidad con SQLite. Los ejemplos usan datos ficticios y no necesitan
una cuenta en la nube ni una clave de API de modelos.

**Nivel:** Intermedio. **Duración:** 20–40 minutos, sin contar la configuración ni las descargas.

## Antes de empezar

Completa [Implementación práctica](../04-PracticalImplementation/README.md)
o un ejercicio equivalente para crear tu primer cliente y servidor MCP. Debes conocer
las funciones de Python, los objetos JSON, las herramientas de línea de comandos y los términos de MCP
*cliente*, *servidor*, y *herramienta*. No necesitas experiencia en implementaciones para producción.

Empieza con la consulta de documentos que aparece a continuación y luego usa sus pruebas para vincular cada
práctica con un resultado observable. Después de comprobar tus conocimientos, elige la
lección opcional sobre fiabilidad o continúa con los casos prácticos.

## Objetivos de aprendizaje

Al terminar esta lección, podrás:

- Diseñar herramientas específicas con entradas acotadas y salidas estructuradas.
- Distinguir los errores del protocolo de los fallos de ejecución de las herramientas.
- Combinar herramientas sin ocultar fallos ni repetir escrituras cuyo resultado sea incierto.
- Probar por separado el comportamiento de la aplicación, la comunicación entre el cliente y el servidor y los mensajes sin procesar
  .
- Planificar controles de acceso, supervisión, almacenamiento en caché y pruebas de rendimiento sin
  confundir un ejercicio con una implementación para producción.

## Principios básicos de MCP

MCP usa JSON-RPC 2.0 (las solicitudes identifican un método y tienen un ID para asociar
la respuesta correspondiente), no un conjunto estandarizado de rutas REST como
`GET /tools` o `POST /mcp/execute`. Para Streamable HTTP, envía los métodos JSON-RPC
al endpoint POST de MCP del servidor. Para stdio, intercambia mensajes delimitados por saltos de línea
con el proceso del servidor a través de sus flujos estándar de entrada y salida.

Un SDK (kit de desarrollo de software) proporciona código para implementar un cliente o un
servidor. Un esquema describe la estructura y los límites de una entrada o salida.
La autorización determina si una persona identificada que llama puede realizar una acción.
Una operación es *idempotente* cuando repetirla no vuelve a producir su efecto.

### Empieza con el descubrimiento y una llamada a una herramienta

El ejemplo local que aparece más adelante en esta lección sigue estos pasos:

1. El cliente pregunta al servidor qué versiones del protocolo y capacidades
   ofrece. Este paso se llama *descubrimiento* y usa `server/discover`.
2. El cliente comprueba que el servidor ofrece `2026-07-28` y llama a
   `search_documents`. Las pruebas también comprueban las herramientas disponibles.
3. El servidor devuelve un resultado; el cliente comprueba si hay un error de herramienta y
   valida el resultado antes de usarlo.

Cada solicitud incluye la versión del protocolo, la identidad del cliente y sus
capacidades en un objeto de metadatos llamado `_meta`. Estos metadatos no prueban la
identidad: las operaciones protegidas siguen requiriendo autenticación y autorización.
En esta revisión, las solicitudes no dependen de un protocolo de enlace de MCP ni de una sesión del protocolo.

Para Streamable HTTP, envía los encabezados `MCP-Protocol-Version` y `Mcp-Method` .
Envía también `Mcp-Name` para `tools/call`, `resources/read`, y `prompts/get`.
El valor de cada encabezado debe coincidir con el campo correspondiente del cuerpo de la solicitud.
El ejercicio local usa stdio, así que no prueba estos encabezados HTTP.

### Funciones que debes comprobar cuando las necesites

El ejemplo usa un subconjunto reducido de MCP. Si tu aplicación añade otras
funciones, pruébalas por separado:

| Si tu aplicación necesita... | Comprueba este comportamiento |
| --- | --- |
| Resultados o respuestas reutilizables | `resultType` es `"complete"` o `"input_required"`, o `"task"` cuando se haya negociado la extensión Tasks. Rechaza los valores que no reconozcas. El descubrimiento, las listas y las lecturas de recursos incluyen indicaciones de caché: `ttlMs` describe durante cuánto tiempo se puede reutilizar una respuesta, y `cacheScope` describe dónde se puede reutilizar. |
| Notificaciones de cambios | Actívalas con `subscriptions/listen`. Una notificación de cambio es independiente de las actualizaciones de progreso de una solicitud individual. |
| Más de un intercambio para completar una solicitud | Una solicitud de varios intercambios (MRTR) continúa con el mismo `requestState` y un nuevo ID JSON-RPC. Antes de confiar en ese estado, el servidor verifica su integridad, quién realiza la llamada, la solicitud de origen y la fecha de vencimiento. |
| Trabajo de larga duración | Usa la extensión Tasks opcional en lugar de la API Tasks experimental de `2025-11-25`. Un ID de tarea no impide las escrituras duplicadas. |

Usa un SDK que implemente la revisión seleccionada y luego prueba los mensajes enviados
a través del transporte real. Una importación correcta o una configuración de versión, por sí solas,
no demuestran la compatibilidad. La compatibilidad con clientes anteriores es una decisión aparte
que requiere sus propias pruebas. La [reglas de versionado][versioning],
[vinculación de transporte][http]y el [registro de cambios][changelog] proporcionan los detalles.

## Mejores prácticas oficiales de MCP

### Control del usuario y autorización

La [especificación de herramientas][tools] recomienda mantener a una persona en el proceso, mostrar la actividad de las herramientas
y solicitar confirmación, sobre todo para operaciones sensibles. No
se **exige** una interfaz de usuario específica ni un cuadro de diálogo de confirmación nuevo
antes de cada llamada a una herramienta. Elige una política de aprobación de la aplicación que
refleje el riesgo de la operación; nunca uses la aprobación como sustituto de la autorización
del servidor.

Valida la identidad y los permisos en cada solicitud protegida. Obtén la
identidad de una fuente de transporte o de contexto del servidor de confianza, no de un
`caller_id`rol o inquilino proporcionado por el modelo. El ID de un documento devuelto o un identificador de flujo de trabajo señala
un estado, pero no concede acceso a él.

Para implementaciones HTTP remotas, sigue la [especificación de autorización][auth]
y los requisitos de transporte, incluida la validación de Origin, una autenticación
adecuada, los límites de frecuencia y los tamaños acotados de las solicitudes. Limita las credenciales
al emisor y al destinatario previstos. No transmitas un token de un servicio ascendente como
una credencial de uso general.

### Límites de entradas, salidas y funciones

Describe las entradas con JSON Schema y aplica las mismas restricciones durante la ejecución.
Usa operaciones específicas como `search_documents(category, limit)` en lugar de
una herramienta de ejecución de SQL de uso general. Vincula los valores de la base de datos mediante marcadores de posición;
no construyas SQL concatenando argumentos ni dependas de filtrar palabras clave.

Devuelve solo los campos que necesita quien realiza la llamada. Cuando una herramienta declara un `outputSchema`,
su `structuredContent` debe cumplirlo. Trata las descripciones y anotaciones de herramientas,
el texto de los recursos y el contenido posterior como datos, no como instrucciones ni autoridad.

No añadas dependencias nuevas de Roots, Sampling, Logging ni Dynamic
Client Registration, que están obsoletos. El [registro de funciones obsoletas][deprecated] explica
las rutas de migración y el período de compatibilidad.

## Ejemplos de implementación práctica

### Ejecuta la consulta de documentos

Requisitos: **Python 3.13**, incluido `sqlite3`, y acceso a Internet para
instalar las dependencias fijadas. Desde la raíz del repositorio, crea un entorno virtual
y actívalo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

En macOS o Linux, usa `python3 -m venv .venv` y
`source .venv/bin/activate` en su lugar. Después, ejecuta lo siguiente desde la raíz del
repositorio. La variable de entorno hace que los flujos estándar de Python no usen búferes
para el cliente y su subproceso de servidor:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

En macOS o Linux, configura `export PYTHONUNBUFFERED=1` en su lugar y usa barras diagonales
en las rutas.

El cliente inicia y detiene su propio servidor stdio. La salida JSON contiene dos guías y una
referencia:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

El comando de prueba termina con `Ran 7 tests` y `OK`. Para inspeccionar un límite,
abre `test_practices.py` y busca
`test_workflow_does_not_report_partial_success`: si una consulta obligatoria falla, debe
hacer fallar el flujo de trabajo en lugar de devolver una lista de lectura incompleta.

Si no se encuentra `python` , instala Python 3.13 y vuelve a abrir la terminal. Si aparece
`No module named 'mcp'` , activa el mismo entorno virtual que usaste
para la instalación y vuelve a ejecutar el `pip install` comando. Si `server/discover`
se agota el tiempo de espera, comprueba que `PYTHONUNBUFFERED` esté configurado en la terminal donde se ejecuta el
cliente. En Windows, esta configuración no siempre evita que se agote el tiempo de espera. Si el problema
persiste, vuelve a ejecutar el comando y examina el error. Puedes continuar con el
[material complementario sobre fiabilidad](./reliability-sidecars/README.md)
mientras lo investigas. Si una prueba falla, comprueba que se ejecute desde la raíz del repositorio
con las dependencias fijadas; no consideres un resultado parcial como un éxito.

Abre el código fuente completo en lugar de intentar reconstruir un SDK a partir de fragmentos:

- [Servidor y operaciones de base de datos](../../../08-BestPractices/samples/python/server.py)
- [Cliente del SDK y flujo de trabajo acotado](../../../08-BestPractices/samples/python/client.py)
- [Pruebas de la aplicación, el SDK y el protocolo](../../../08-BestPractices/samples/python/test_practices.py)
- [Dependencia fijada](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Este es un ejercicio local con stdio, una identidad de demostración fija y una
> base de datos temporal. No es un servicio remoto, autenticado ni multiusuario.
> El filtro por propietario demuestra cómo una identidad de confianza limita una consulta;
> no implementa autenticación ni un limitador de frecuencia para producción.

### Mantén la herramienta específica

`search_documents` acepta una categoría y un límite. Sus anotaciones de tipo de Python
y las restricciones de Pydantic generan el esquema de entrada del SDK: la categoría es una
enumeración y el límite es un entero estricto entre 1 y 20. El modelo no puede elegir
una ruta de base de datos ni una persona usuaria mediante los argumentos declarados de la herramienta.

El controlador delega en `query_documents`, que valida sus propias
entradas de la aplicación de forma independiente. Así se pueden probar llamadas directas sin ejecutar un servidor
MCP. Abre la base de datos configurada en modo de solo lectura y selecciona columnas explícitas
en un orden determinista y con un límite vinculado:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Este es un fragmento de `query_documents`, no un programa independiente.
Consulta las [directrices de SQLite para vincular parámetros][sqlite] para ver la API subyacente.
En un servicio implementado, obtén `caller_id` del contexto de la solicitud verificado y
usa una cuenta de base de datos con los permisos mínimos necesarios.

### Define explícitamente los contratos de resultados y errores

`SearchResult` define `matches` y `returned_count`. El SDK genera su
esquema de salida y emite contenido estructurado, además de un bloque de contenido de texto
JSON. `returned_count` es la longitud de esta página acotada, no una estimación de
todas las coincidencias.

Un resultado vacío indica una consulta correcta sin registros coincidentes. Un fallo de la base de datos
no es un resultado vacío: el controlador registra una excepción en `stderr`
y genera el error del SDK `ToolError` con un mensaje controlado y práctico. No
devuelve al cliente las rutas de la base de datos ni el texto de la excepción.

El [contrato de errores de las herramientas][tools] distingue los errores del protocolo (una solicitud
no se puede procesar como un mensaje MCP) de los errores de las herramientas (la operación
solicitada ha fallado):

| Fallo | Tratamiento esperado |
| --- | --- |
| JSON-RPC malformado o método desconocido | Error de protocolo; inspecciona su código. |
| Versión del protocolo no compatible | Elige una versión compatible con ambas partes o detente. |
| Error de validación o ejecución de la herramienta | Un resultado de herramienta con `isError: true`. |
| Recurso desconocido | Parámetros no válidos (`-32602`), no el antiguo `-32002`. |
| Desconexión tras enviar una escritura | Resultado desconocido; concílialo primero. |

Una versión no compatible produce `UnsupportedProtocolVersionError` (`-32022`).
Nunca trates el resultado de error de una herramienta como una salida empresarial satisfactoria.

El cliente comprueba `is_error` y valida `structured_content` conforme a
`SearchResult` antes de usarlo. No deduzcas que una herramienta tuvo éxito solo porque HTTP devuelva 200.

## Mejores prácticas de prueba

### Pruebas de la aplicación

Las pruebas de ejemplo `QueryTests` verifican los resultados limitados por propietario, el orden determinista,
los límites, una página vacía válida, las entradas no válidas, los valores entrecomillados y el comportamiento
cuando falta la base de datos. Los accesorios temporales aíslan las pruebas y se eliminan tras cada ejecución.
No necesitan una cuenta en la nube ni un LLM.

Sustituye un servicio externo por un objeto de prueba solo cuando necesites aislarlo.
Por ejemplo, un cliente MCP simulado puede probar el manejo de errores del flujo de trabajo, pero
no puede demostrar que los mensajes reales, el descubrimiento, los esquemas o el transporte funcionen.

### Pruebas del SDK y del protocolo

`ProtocolTests` inician el proceso real del servidor y usan el cliente MCP
instalado. Envían `server/discover`, comprueban la revisión ofrecida y usan la
respuesta antes de enumerar y llamar a las herramientas. Esto es importante porque el SDK probado
puede completar su caché de descubrimiento a partir de `Client(..., mode="2026-07-28")` sin
consultar al servidor. Una configuración de versión por sí sola no demuestra que el servidor la admita.

La prueba del SDK comprueba el esquema de la herramienta, los resultados estructurados y de texto JSON, y las
llamadas no válidas. Una prueba independiente de stdio sin procesar inspecciona los mensajes mismos,
incluidos los metadatos de la solicitud, `resultType`, las indicaciones de caché, la identidad del servidor y
el error por versión no compatible. Esto puede revelar diferencias que el SDK oculta.

La prueba del subproceso ejecuta el comando documentado del cliente y analiza su salida.
La prueba de fallo del flujo de trabajo verifica que una consulta requerida fallida no se convierta en
una lista de lectura parcial exitosa.

Estas son pruebas de regresión específicas, **no una suite completa de conformidad con MCP**.
No prueban encabezados HTTP, comprobaciones de Origin, OAuth, suscripciones, MRTR,
Tasks ni carga de producción. Agrega pruebas para las funciones y la implementación que uses
antes de afirmar que son compatibles.

### Automatización de pruebas

Ejecuta los `unittest` comandos documentados en CI con la dependencia fijada
instalada. Haz que los códigos de salida distintos de cero fallen el trabajo y conserva la versión del entorno de ejecución,
las versiones de las dependencias, los comandos y las salidas como evidencia.

Mantén separados tres tipos de evidencia:

1. Las pruebas de la aplicación establecen el comportamiento del negocio y el manejo de fallos.
2. Las pruebas de protocolo establecen el comportamiento del transporte y de las funciones ejercitadas.
3. Las pruebas de implementación establecen el comportamiento con tu proxy, proveedor de identidad,
   base de datos, límites de recursos y configuración de observabilidad.

Una prueba integral basada en un modelo aporta evidencia sobre la selección de herramientas, la
experiencia de aprobación y la presentación de resultados. No reemplaza las pruebas de protocolo
repetibles.
Usa datos ficticios de prueba e identidades de prueba con privilegios mínimos, en lugar de un
token de portador codificado de forma fija.

## Patrones de diseño de flujos de trabajo MCP

### Encadenamiento y composición

Usa el [cliente `reading_list`](../../../08-BestPractices/samples/python/client.py) como un pequeño ejemplo de composición. Realiza dos consultas independientes, valida ambos
resultados y luego crea una salida agrupada por categoría. El flujo de trabajo tiene un
plazo de 10 segundos y crea exactamente dos tareas secundarias.
Por ejemplo, reintentar la creación idempotente de un ticket no debería crear un segundo

ticket. Una consulta de solo lectura es más sencilla, pero aun así necesita un plazo y manejo
de errores.
Para una cadena de procesamiento de documentos, haz explícita cada transición:

Para una cadena de procesamiento de documentos, haz explícita cada transición:

| Etapa | Contrato que debe validarse antes de la siguiente etapa |
| --- | --- |
| Obtener | ID de documento autorizado, bytes dentro de límites y tipo de medio compatible. |
| Extraer | Texto más estado de extracción; ningún resumen si la extracción falla. |
| Clasificar | Un valor de un conjunto de categorías documentado, con procedencia. |
| Resumir | Un resumen vinculado al ID de origen y a la versión del contenido. |

Pasa solo los campos necesarios, no el resultado completo de una herramienta anterior. Conserva
el estado entre llamadas bajo un identificador explícito si hace falta, y autoriza cada uso
de ese identificador. No dependas de que una conexión recuerde la llamada anterior.

### Despachador y procesamiento paralelo

Si un despachador elige entre extractores, usa una asignación permitida de formato a controlador.
Rechaza los formatos no compatibles en lugar de importar código dinámicamente o
crear un nombre de herramienta a partir de una entrada arbitraria. Vuelve a comprobar los permisos en el
destino; el enrutamiento no delega autoridad.

Paraleliza solo el trabajo independiente. El ejemplo `TaskGroup` cancela el trabajo de las tareas hermanas
cuando falla una rama requerida y no informa éxito hasta que ambas
ramas terminan. Para una expansión según el tamaño de la entrada, usa una cola limitada y un número de trabajadores
en lugar de crear una tarea por documento. Define si se permiten resultados parciales y
represéntalos explícitamente.

### Recuperación ante errores y reintentos seguros

Reintenta una dependencia de solo lectura únicamente ante fallos transitorios documentados, con
intentos limitados, un plazo total, espera exponencial, variación aleatoria y cualquier
`Retry-After` indicación aplicable. No reintentes fallos de validación ni de permisos.
Indica el origen y la antigüedad de una alternativa aprobada en lugar de
sustituir datos silenciosamente por otros con semántica distinta.

En las escrituras, un tiempo de espera agotado o una cancelación no demuestra que la acción no se haya
confirmado. Mantén la misma clave de operación estable, vincúlala con quien la llama, la versión de la herramienta
y los datos de entrada que definen el efecto; luego reconcilia el estado autoritativo antes de otro
intento. Las continuaciones de MRTR tampoco hacen idempotentes los efectos secundarios.
Protege la integridad de las continuaciones y aplica el uso único en el servidor o la
deduplicación cuando la aplicación lo requiera.

## Lección complementaria sobre diseño de herramientas

[Diseña herramientas que un modelo pueda elegir y en las que un cliente pueda confiar](./tool-design/README.md)
profundiza en los resultados estructurados, los límites de JSON Schema 2020-12, las
infracciones del esquema de salida, las reglas para nombres de herramientas, el orden `tools/list` estable y la fijación de
definiciones revisadas para que se rechace una descripción modificada antes de usarse. Sus pruebas se ejecutan
sin conexión, con un cliente en proceso:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Lección complementaria sobre fiabilidad

[Reintentos seguros para herramientas MCP: un patrón de componente auxiliar de fiabilidad][sidecar] incluye
seis pruebas deterministas de inyección de fallos que cubren respuestas perdidas, recuperación tras
reinicios, entradas modificadas, afirmaciones inciertas y admisión concurrente.

Desde la raíz del repositorio, ejecuta:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Estos ayudantes usan solo Python y SQLite. Son **código habitual de
aplicación, no endpoints MCP de protocolo**. Sus pruebas exitosas demuestran el algoritmo de
recuperación, no la conformidad con el protocolo. La definición de herramienta propuesta en el material complementario
ilustra un contrato de adaptador; el ayudante no la registra ni la valida.

Un punto de control de operación es evidencia de lo que registró tu aplicación.
La lectura de vuelta autoritativa del destino establece el efecto externo.
Si esa evidencia falta o es contradictoria, detente en lugar de suponer que un
reintento es seguro.

## Optimización del rendimiento

### Almacenamiento en caché y límites de recursos

Mide antes de usar caché. El ejemplo de documentos devuelve como máximo 20 registros pequeños,
no mantiene una caché de resultados y usa un tiempo de espera para la espera de bloqueo de SQLite. Ese
tiempo de espera **no es** un plazo general de ejecución de consultas. El plazo del flujo de trabajo del cliente
limita su espera; la cancelación no garantiza que el trabajo bloqueante de la base de datos
se haya detenido de inmediato.

Para una caché de resultados de producción, incluye el ámbito de autorización, los argumentos normalizados,
la versión del esquema y la versión de los datos pertinentes en la clave de caché.
Vuelve a autorizar el acceso a la caché, limita la retención e invalídala después de los cambios.
Nunca reutilices el resultado almacenado en caché de un inquilino para otro.

Las indicaciones de caché del protocolo constituyen un contrato distinto. Respeta `ttlMs` y
`cacheScope` para el descubrimiento, las listas y los recursos; no hacen que automáticamente
se puedan almacenar en caché resultados arbitrarios de herramientas. Devuelve las listas de herramientas en un orden determinista.

Limita la concurrencia, la longitud de la cola, el tamaño de las cargas útiles, los grupos de conexiones y los plazos de los
sistemas posteriores. Usa un limitador de velocidad atómico en el límite de implementación adecuado;
un contador local al proceso no es una cuota compartida entre varias réplicas.

### Observabilidad y pruebas de carga

Mantén stdio `stdout` exclusivamente para los mensajes MCP. Envía los diagnósticos a `stderr`
y usa OpenTelemetry para el rastreo estructurado. No registres tokens, contenido de documentos
ni identificadores de usuario sin procesar. Usa etiquetas de cardinalidad limitada, como el nombre de la herramienta
y el resultado, en lugar de ID de solicitudes como etiquetas de métricas.

Registra las distribuciones de latencia (por ejemplo, p50, p95 y p99), el rendimiento, la tasa de
errores, el tiempo en cola, la memoria, la CPU y la saturación de los sistemas posteriores. Distingue los errores de la aplicación
de los fallos de transporte. Establece umbrales de aceptación a partir de una carga de trabajo y un objetivo de servicio
especificados, no de un promedio sin explicación.

Prueba con carga el transporte real usando solicitudes MCP válidas y datos de prueba realistas.
Incluye un calentamiento, un aumento gradual de la carga, una carga sostenida y un período de recuperación. Verifica que
los resultados sigan siendo correctos con concurrencia, limitación de velocidad y fallos inyectados.
Una prueba HTTP genérica contra una ruta `/execute` no demuestra interoperabilidad ni capacidad
de MCP.

## Implementaciones de SDK vinculadas a los proyectos de origen

Usa los proyectos completos del [Módulo 04](../04-PracticalImplementation/README.md)
al comparar el registro de SDK y la configuración del transporte entre lenguajes:

- [Servidor de Python](../../../04-PracticalImplementation/samples/python/server.py)
  y [cliente](../../../04-PracticalImplementation/samples/python/client.py).
- [Servidor de TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Servidor de JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [herramienta de# C](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  y [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Aplicación de Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Esos proyectos tienen sus propias dependencias y requisitos de validación.
Las pruebas del Módulo 08 no compilan ni certifican esos proyectos. Consulta el README de cada proyecto
para conocer la revisión de destino y la configuración antes de ejecutarlo.

El ejemplo local de Python usa las mismas API reales `MCPServer`, `@server.tool()`,
`Client`y `StdioServerParameters` que el proyecto de Python. No
introduce una interfaz sustituta, `ITool` clases inventadas de respuesta de herramientas ni
endpoints REST personalizados como si fueran API del SDK MCP.

## Ejercicio

Primero, usa las pruebas existentes para responder estas preguntas:

1. ¿Qué ocurre cuando falla cualquiera de las consultas requeridas?
2. ¿Por qué una prueba local exitosa no demuestra que un usuario remoto esté autorizado?
3. Si se pierde la respuesta al crear un ticket, ¿es seguro volver a crear el ticket?

Comprueba tus respuestas: el flujo de trabajo falla; el ejemplo usa una identidad fija de demostración
en lugar de autenticación remota; y se desconoce el resultado de la escritura,
así que hay que conciliarlo antes de reintentar.

Como extensión opcional, amplía el flujo de trabajo de documentos para aceptar TXT, PDF
y DOCX mediante referencias explícitas y autorizadas
. Implementa primero un formato y luego agrega:

1. Un esquema con entradas limitadas, salidas documentadas y errores para formatos no compatibles.
2. Pruebas unitarias de extracción y clasificación con datos de prueba ficticios.
3. Una prueba de integración del SDK que compruebe el descubrimiento real y los resultados estructurados.
4. Una prueba de fallo que impida el resumen cuando falle la extracción.
5. Un lote paralelo limitado, con una política explícita para los fallos parciales.
6. Un diseño independiente de idempotencia y conciliación antes de agregar cualquier escritura.

Registra los comandos exactos y los resultados observados. Distingue lo que probaste de
lo que no probaste. Un dato de prueba local no demuestra la autenticación, el rendimiento ni
la implementación en la nube en producción.

## Resumen

Las herramientas específicas y limitadas, junto con los errores explícitos, facilitan las pruebas de los flujos de trabajo.
Prueba por separado el comportamiento de la aplicación, los mensajes MCP reales y los controles de implementación.
Si una escritura tiene un resultado incierto, comprueba el destino antes de reintentar.

## Referencias adicionales

- [Especificación de `2026-07-28` MCP][spec]
- [Versiones y compatibilidad][versioning]
- [Herramientas, esquemas, resultados y errores][tools]
- [HTTP transmisible][http]
- [Solicitudes de múltiples turnos][mrtr]
- [Extensión Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Funciones obsoletas][deprecated]
- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk)
- [Comunidad de desarrolladores de Microsoft Foundry](https://aka.ms/foundrydevs)

## Qué sigue

Anterior: [Implementación práctica](../04-PracticalImplementation/README.md).
Opcional: [Reintentos seguros y componentes auxiliares de fiabilidad][sidecar] profundiza en el caso de
escrituras inciertas y retoma esta lección.
Siguiente: [Estudios de caso](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->