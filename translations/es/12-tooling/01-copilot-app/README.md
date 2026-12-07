# Uso de servidores MCP en la aplicación GitHub Copilot

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Anterior:** [Descripción general del módulo 12](../README.md)

**Nivel:** Intermedio. **Tiempo:** 45–90 minutos, sin incluir la instalación,
las descargas de dependencias ni el aprovisionamiento en la nube.

Conecta un servidor de documentación y una calculadora local a la
[aplicación de GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
La aplicación es el **host**: su cliente MCP se conecta a cada servidor y pone las herramientas seleccionadas
a disposición del agente. Una **herramienta** es una operación que ofrece un servidor, como
sumar dos números. Un prompt por sí solo no demuestra que se haya ejecutado una herramienta; inspecciona la
llamada a la herramienta y su resultado.

Los ejercicios usan dos formas de comunicación, llamadas **transportes**. HTTP se conecta
a un punto de conexión de red, o URL. Con **stdio**, la aplicación inicia un proceso
de servidor local e intercambia mensajes a través de su entrada y salida estándar.

## Objetivos de aprendizaje

- Encuentra y administra servidores MCP en la aplicación.
- Conecta un servidor de documentación alojado y comprueba los resultados de sus herramientas.
- Registra un servidor stdio local con un ejecutable y argumentos.
- Distingue la configuración de transporte, la autenticación y la compatibilidad del protocolo.

## Antes de comenzar

Necesitas la [aplicación de GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
una cuenta con sesión iniciada que tenga permiso para usarla y permiso para agregar servidores MCP.
El ejercicio de Microsoft Learn requiere acceso a Internet. El ejercicio de la calculadora
requiere una sesión local, un clon de este repositorio y CPython 3.13.17.
No se necesitan recursos en la nube ni claves de API.

Para el ejercicio local, crea un entorno virtual e instala las
[dependencias del ejemplo de calculadora](../../03-GettingStarted/samples/python/README.md).
Es posible que la aplicación no herede el entorno activado ni el directorio
de trabajo de tu terminal, así que anota las rutas absolutas a su ejecutable de Python y a
`mcp_calculator_server.py`.

Los pasos siguen las [instrucciones de personalización de la aplicación](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Las capturas de pantalla muestran un diseño anterior. La interfaz actual de la aplicación y su conexión
a estos servidores no se han probado aquí, por lo que las etiquetas y los mensajes pueden diferir.
Si la política de la organización te impide continuar, consulta con tu administrador.

## Paso 1: Encuentra los controles MCP

1. En la barra lateral de la aplicación, selecciona **Personalizar** y, luego, **MCP**.
2. Explora los servidores disponibles o elige la opción para añadir un servidor personalizado.
3. Para administrar un servidor que ya está instalado, abre **Instalados**.

Los servidores MCP configurados en el repositorio y mediante la CLI también están disponibles en la aplicación,
según las instrucciones oficiales. Comprueba el ámbito de la configuración antes de
cambiarla: una instalación personal y un servidor definido en el repositorio no son la
misma configuración. No copies la configuración de VS Code en la aplicación ni des por sentado que todos los clientes
usan el mismo esquema de configuración.

Revisa el editor, el origen, el acceso solicitado y el comando de inicio del servidor
antes de instalarlo. Un servidor local ejecuta código en la máquina que lo inicia.
Habilita solo las herramientas necesarias para el ejercicio y revisa los permisos de las herramientas antes de
permitir la ejecución. No des por sentado que añadir un servidor otorga acceso sin restricciones
ni que todas las versiones de la aplicación requieren reiniciarse; revisa su estado y las instrucciones
de recarga.

## Paso 2: Conectar Microsoft Learn

El [servidor MCP de Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
busca en la documentación oficial y recupera artículos y ejemplos de código. Su
punto de conexión publicado usa Streamable HTTP y no requiere autenticación.
Streamable HTTP puede devolver una respuesta como un flujo de eventos. Los eventos enviados por el servidor
(SSE) son el formato usado para ese flujo; el transporte SSE anterior es una
opción independiente.

1. En **Personalizar** > **MCP**, busca Microsoft Learn. Si aparece en la lista, selecciónalo y
   revisa las indicaciones de instalación. Si no aparece en la lista, añade un servidor
   personalizado con estos valores:

   | Configuración | Valor |
   | --- | --- |
   | Nombre | `Microsoft Learn` |
   | Transporte | HTTP (HTTP en streaming), no el transporte SSE heredado |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autenticación | Ninguna; no añadas credenciales |

2. Confirma el punto de conexión y completa la instalación. En **Instalados**, revisa
   el estado de la conexión y cualquier error notificado.
3. En un chat donde el servidor esté disponible, envía:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Inspecciona la invocación de la herramienta, sus argumentos y los enlaces a la documentación devueltos.
   Una respuesta del modelo sin un resultado de la herramienta no demuestra que
   esta conexión haya funcionado. Si la herramienta no está disponible, revisa el estado del servidor,
   las restricciones de las políticas y los errores, en lugar de considerar que la respuesta es satisfactoria.

El punto de conexión ha devuelto resultados utilizando la revisión heredada `2025-03-26`.
No se ha establecido su compatibilidad con `2026-07-28`; una búsqueda
exitosa no permite determinar qué revisión utilizó tu aplicación.

Abrir el endpoint en un navegador no es una prueba de MCP. La documentación de Learn
señala que el acceso desde el navegador puede devolver HTTP 405. Una conexión fallida tampoco es
motivo para desactivar la verificación de TLS ni para añadir credenciales a este endpoint público.

## Paso 3: Conecta tu propio servidor stdio

Usa la [calculadora de Python](../../03-GettingStarted/samples/python/README.md).
Expone `add`, `subtract`, `multiply` y `divide`, y no necesita una clave de API
ni una base de datos.

1. En una terminal, cambia a `03-GettingStarted/samples/python` en tu clon,
   activa el entorno virtual descrito en el README de ejemplo y ejecuta:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Los mismos comandos funcionan en macOS y Linux después de activar el entorno.
   Espera `1 passed`. La prueba inicia la calculadora con la opción `-u` de Python
   para obtener una salida sin búfer. Comprueba la calculadora mediante stdio, no su conexión
   con la aplicación. Resuelve cualquier fallo de dependencias o de pruebas antes de continuar.
2. En **Personalizar** > **MCP**, añade un servidor personalizado con la siguiente configuración.
   Los nombres exactos de los campos dependen de la versión de la aplicación; la captura de pantalla antigua de abajo
   llama **Local** al transporte stdio.

   | Configuración | Valor |
   | --- | --- |
   | Nombre | `Calculator` |
   | Transporte | stdio (Local), no HTTP ni SSE heredado |
   | Comando | Ruta absoluta al ejecutable de Python de tu entorno virtual |
   | Argumentos | `-u`, seguido de la ruta absoluta a `mcp_calculator_server.py`, como dos argumentos |
   | Variables de entorno | Ninguna requerida por este ejemplo |

   Por ejemplo, en Windows el comando podría ser
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   y el argumento del script podría ser
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Sustituye ambos por tus rutas reales. Si una ruta contiene espacios, mantén el
   ejecutable separado de sus argumentos. Introduce `-u` antes de la ruta del script
   y conserva la ruta del script como un solo argumento siguiendo las reglas del formulario para introducir argumentos.
   Esto configura el proceso del servidor de la aplicación por separado de la prueba.

   ![Captura de pantalla de un formulario antiguo de servidor personalizado que muestra el transporte Local, el comando, los argumentos y las variables de entorno.](../../../../translated_images/es/config-stdio.7f605ca4d41a23a1.webp)

   Los marcadores de posición del servidor de archivos de la captura de pantalla no son valores para este
   ejercicio de la calculadora. El host inicia el proceso stdio; no inicies un
   servidor HTTP independiente ni introduzcas una URL. Fuera de Windows, selecciona el ejecutable de Python de tu entorno virtual
   correspondiente a ese sistema operativo.

3. Guarda la configuración y revisa el estado del servidor y las herramientas expuestas.
4. En un chat donde el servidor esté disponible, envía:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Confirma que la invocación de `add` realmente se ejecutó con esos argumentos y
   devolvió `8`. Si quieres, repite con `divide`, usando `a=10` y `b=0`, para
   inspeccionar el error de la herramienta en lugar de interpretarlo como un resultado válido.

Para stdio, stdout transporta mensajes MCP. Los diagnósticos del servidor deben ir en stderr
en su lugar. Que un proceso espere entrada MCP en una terminal no demuestra un fallo ni
un éxito; usa un cliente MCP para comprobar la detección, el listado y la invocación.

La conexión entre la aplicación y la calculadora, y la presentación de sus errores, no se han
probado aquí. La prueba independiente no determina qué revisión utilizará la aplicación
instalada.

## Paso 4: Configurar la autenticación y las variables de entorno

Para un servidor HTTP que requiera autenticación, sigue las instrucciones de su proveedor.
Prefiere el flujo de inicio de sesión de OAuth compatible con el host cuando el proveedor
requiera OAuth, un protocolo para conceder acceso limitado a un servicio. Un identificador de
cliente de OAuth identifica a un cliente; no es un token de acceso
y escribirlo por sí solo no completa la autorización.

Si un proveedor requiere explícitamente un encabezado de clave de API, introdúcelo solo en la
configuración prevista del servidor y confirma cómo la almacena el host. No pegues
tokens en prompts, capturas de pantalla, código fuente ni configuraciones compartidas. Usa
HTTPS para los endpoints remotos; mantén cualquier listener HTTP de desarrollo vinculado a
loopback en la máquina que ejecuta el cliente.

![Captura de pantalla de un formulario antiguo de servidor HTTP que muestra la URL, los encabezados y un campo opcional para el ID de cliente OAuth.](../../../../translated_images/es/config-http.b30537274d2c549a.webp)

Este formulario anterior ilustra campos específicos del transporte, no el soporte verificado
para el flujo OAuth de cada proveedor. Aquí no se han probado el almacenamiento de credenciales, el registro de OAuth,
la renovación de tokens ni las conexiones autenticadas.

Para stdio, proporciona las variables de entorno requeridas al proceso hijo en lugar
de incluir secretos en sus argumentos de línea de comandos. No asumas que se heredan variables
arbitrarias de un shell interactivo. La calculadora no requiere secretos.
Revisa los permisos de un servidor incluso cuando no se requieren credenciales.

## Comprobar la compatibilidad del protocolo por separado

La [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
constituye la base, no una afirmación general sobre todos los hosts y servicios externos.

- [Versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  cada solicitud moderna incluye metadatos del protocolo; no hay un protocolo `initialize`
  de enlace. Los servidores implementan `server/discover`, que los clientes pueden usar para
  conocer las versiones y capacidades compatibles.
- [HTTP transmisible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  las solicitudes usan POST, encabezados de versión y método, y metadatos de solicitud correspondientes.
  `tools/call` también requiere `Mcp-Name`. Se eliminan las sesiones del protocolo y el antiguo flujo GET SSE.
  La respuesta de una solicitud aún puede ser un flujo SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  un proceso hijo local se comunica a través de stdin y stdout. Seleccionar stdio
  no selecciona por sí solo el protocolo moderno.

La opción de transporte heredada **SSE** no es lo mismo que una respuesta SSE a una
solicitud de Streamable HTTP. Úsela solo cuando se conecte deliberadamente un
servicio heredado con un cliente compatible. Registre cualquier conexión heredada como heredada,
no como evidencia de compatibilidad moderna.

La prueba independiente del calculador verifica el descubrimiento moderno y las llamadas; no
demuestra qué revisión seleccionó la aplicación. Para tu propia conexión, registra la compilación del host,
la versión del servidor, el transporte, la revisión del protocolo observada, los argumentos de la herramienta
y el resultado o error. Las versiones del SDK y un indicador de conexión en verde no son
evidencia del protocolo en el cable.

## Solución de problemas

| Síntoma | Qué comprobar |
| --- | --- |
| Microsoft Learn no aparece en la lista | Añádelo como servidor HTTP personalizado usando la URL anterior; comprueba la política de tu organización y el acceso a la red. |
| La calculadora no se inicia | Comprueba las rutas absolutas de Python y del script, el transporte stdio seleccionado y si las dependencias están instaladas en ese entorno de Python. Vuelve a ejecutar el comando pytest. |
| La prueba de la calculadora agota el tiempo de espera en `server/discover` | Comprueba las versiones de Python y del SDK, y repite la prueba. La prueba inicia el servidor con `-u`; si sigue fallando, registra el error en lugar de dar por hecho que la conexión funciona. |
| La conexión de la calculadora de la aplicación agota el tiempo de espera | Comprueba que `-u` preceda a la ruta del script en los argumentos del servidor de la aplicación. Si la conexión sigue fallando, inspecciona el estado y el error del servidor. |
| La herramienta no está disponible en el chat | Comprueba el estado del servidor y las herramientas habilitadas en **Instalado**; luego revisa cualquier solicitud de permiso o error. Confirma que el chat utiliza el entorno donde está disponible el servidor. |
| Una respuesta no incluye una llamada a la herramienta | Solicita explícitamente la herramienta indicada e inspecciona la invocación. No consideres una respuesta sin ayuda de la herramienta como una conexión exitosa. |
| La división por cero devuelve un error | Es lo esperado: el ejemplo rechaza un divisor igual a cero. Prueba con un divisor distinto de cero para obtener un resultado satisfactorio. |

No desactive la verificación de TLS ni comparta credenciales para solucionar un error.

## Resumen

Has aprendido a configurar un servidor HTTP alojado y un servidor stdio local,
y luego a distinguir una invocación real de una herramienta de una respuesta no verificada. Mantén
la autenticación, los permisos de las herramientas y la compatibilidad del protocolo como comprobaciones separadas
al conectar tus propios servicios.

Como comprobación final, explica por qué un resultado satisfactorio de `add` no demuestra que la aplicación
haya usado `2026-07-28`: una conexión heredada compatible podría producir el mismo resultado.
Cuando hayas terminado, desactiva o elimina el servidor de calculadora en **Personalizar** >
**Instalados** si ya no lo necesitas.

Vuelve a la [descripción general del módulo](../README.md#finish-the-journey) para elegir un
siguiente proyecto o compartir lo que aprendiste.

## Recursos adicionales

- [Personalizar la aplicación de GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referencia de configuración del repositorio de la aplicación](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Usa `.github/github-app.yml` para la configuración del repositorio de la aplicación; no supongas que es
  un esquema de configuración del servidor MCP.
- [Servidor MCP de Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Canales de comunicación de la comunidad MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->