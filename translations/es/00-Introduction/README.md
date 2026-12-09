# Introducción al Model Context Protocol (MCP)

[![Video opcional: introducción al Model Context Protocol](../../../translated_images/es/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

El video es opcional; esta lección escrita contiene la información que necesitas.
El video tiene subtítulos automáticos en inglés, pero no se ha
verificado su precisión. Podría describir una revisión anterior del protocolo.

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Puede que un asistente de IA necesite consultar un documento o calcular un resultado antes de
responder. ¿Cómo se conecta su aplicación con estas funciones sin
crear una integración diferente para cada una? MCP ofrece una forma compartida para que
la aplicación se comunique con el software que las ofrece.

**Tiempo estimado:** 20–40 minutos para los conceptos, sin contar la configuración. No
necesitas instalar nada, tener una cuenta o una clave de API, ni experiencia en programación para leer
la lección o completar el ejercicio de reflexión. Tener familiaridad con un asistente de IA
es útil, pero no es necesario. La práctica local opcional al final requiere
otros 45–90 minutos, sin contar la descarga de paquetes.

## Objetivos de aprendizaje

Después de esta lección, podrás:

- Explicar qué conecta MCP y por qué resulta útil un protocolo común.
- Identificar el host, el cliente, el servidor y el modelo en una interacción sencilla.
- Distinguir entre herramientas, recursos y prompts.
- Describir dónde intervienen los permisos y la aprobación del usuario en una solicitud de herramienta.

## ¿Qué es el Model Context Protocol?

El **Model Context Protocol (MCP)** es un **protocolo abierto** mediante el cual las
aplicaciones de IA se conectan a datos y operaciones. Un **protocolo** es un conjunto de reglas
para intercambiar mensajes. Un **modelo de lenguaje grande (LLM)** es un modelo entrenado
para comprender y generar lenguaje. Una **herramienta** es una operación que una aplicación
puede solicitar, como una búsqueda o un cálculo. Un **servidor** MCP es un programa
que ofrece herramientas o datos. Un **cliente** MCP es parte de la aplicación que
envía solicitudes a un servidor. Una interfaz de programación de aplicaciones (API) es una
forma de que el software solicite la funcionalidad de otro componente. Un LLM puede
sugerir una acción, pero la aplicación decide si la realiza y qué
resultados comparte con el modelo.

---

## Por qué importa un protocolo compartido

A medida que crecen las aplicaciones de IA, un protocolo compartido puede facilitar la creación,
modificación y reutilización de integraciones. MCP ayuda de las siguientes maneras:

- Proporciona una interfaz común entre los clientes de aplicaciones y los servidores
- Reduce las soluciones personalizadas, frágiles y puntuales
- Permite reutilizar servidores compatibles en distintas aplicaciones host

Sigue el
[repositorio oficial de MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
para conocer los cambios del protocolo y su gobernanza. Que sea un protocolo abierto no garantiza
que todas las implementaciones admitan la misma revisión o las mismas funciones opcionales.

## Cómo MCP reduce el trabajo repetido de integración

Sin un protocolo compartido, una aplicación podría necesitar una integración independiente
para cada herramienta o fuente de datos. MCP sustituye parte de ese trabajo repetido por
mensajes comunes. Cada servidor sigue necesitando su propia integración con el servicio
que expone, y la compatibilidad y el mantenimiento siguen siendo importantes.

### Ventajas de un protocolo compartido

| Ventaja | Descripción |
| --- | --- |
| Compatibilidad | Una forma común para que distintas aplicaciones se comuniquen |
| Coherencia | Formatos de mensaje comunes |
| Reutilización | Los servidores pueden compartirse con hosts que tengan permiso para usarlos |
| Velocidad de desarrollo | Las bibliotecas compartidas reducen el trabajo repetido de integración |

---

## Arquitectura de MCP

MCP sigue un **modelo cliente-servidor**, en el que:

- Los **hosts MCP** son aplicaciones, como un editor de código o un asistente, que coordinan
  el acceso al modelo, la interacción con el usuario y los permisos. Un host puede usar un modelo
  local o un proveedor de modelos remoto.
- Los **clientes MCP** son componentes del protocolo dentro de un host que envían solicitudes a
  servidores MCP.
- Los **servidores MCP** ofrecen herramientas, recursos, prompts y otras funciones del protocolo.

### Qué puede ofrecer un servidor

- **Recursos** – Datos que un cliente puede leer, como un documento.
- **Prompts** – Plantillas de mensajes reutilizables que ayudan a los usuarios o a las aplicaciones
  a orientar un modelo.
- **Herramientas** – Operaciones que un cliente puede solicitar, como una búsqueda o un cálculo.

Los siguientes detalles opcionales del protocolo no son necesarios para el ejercicio:

- **Entrada adicional** – Si un servidor necesita más información para completar una
  operación, puede pedirle al host que solicite esa información. El host puede preguntarle
  al usuario, comprobar sus reglas y enviar una nueva solicitud con la respuesta aprobada.
- **Muestreo** – Una función antigua que permitía a un servidor pedirle al host que usara su
  modelo. El muestreo está obsoleto (ya no se recomienda para nuevas
  implementaciones) en MCP `2026-07-28`. Los servidores nuevos no deberían adoptar el muestreo.
  Un servidor que necesite un modelo puede usar una conexión independiente y aprobada a un
  servicio que proporcione un modelo. MCP no ejecuta modelos.
- **Raíces** – Una función antigua para compartir ubicaciones del sistema de archivos con un servidor.
  Las raíces están obsoletas (ya no se recomiendan para nuevas implementaciones) en MCP
  `2026-07-28`. Usa entradas de herramientas, identificadores de recursos o una configuración
  de servidor de confianza.

### Cómo viajan los mensajes

MCP define tanto los mensajes como la forma en que viajan:

- **Mensajes**: MCP usa JSON-RPC 2.0, una forma común para que el software envíe
  solicitudes y respuestas.
- **Transporte**: La entrada y salida estándar (stdio) permite que un host se comunique
  con un programa local. HTTP transmisible se conecta a un servidor mediante HTTP; el
  servidor puede ejecutarse en el mismo equipo o en otro. Puede usar eventos enviados por el servidor
  (SSE) para enviar una respuesta por partes a medida que estén listas. El transporte HTTP+SSE anterior
  está obsoleto (ya no se recomienda para nuevas implementaciones).

Todavía no necesitas memorizar los detalles de los mensajes. En MCP `2026-07-28`, cada
solicitud incluye detalles del protocolo y del cliente en los metadatos (información
adicional adjunta a la solicitud). Un servidor puede indicarle a un cliente qué
funciones admite. Si sus versiones del protocolo no coinciden, el servidor
devuelve un error. La aplicación sigue siendo responsable de hacer seguimiento de su propio
estado y decidir quién puede realizar cada acción.

---

## Cómo funciona una solicitud MCP

Por ejemplo, un asistente podría usar un servidor de calculadora para responder una pregunta:

1. El usuario hace una pregunta al host. El host comprueba qué funciones ofrece el servidor
   y enumera las herramientas disponibles mediante su cliente MCP.
2. El modelo recibe el contexto permitido y las descripciones de las herramientas, y podría proponer
   una llamada a una herramienta.
3. El host comprueba sus reglas sobre las acciones permitidas, obtiene las aprobaciones necesarias
   y envía la llamada a través del cliente. El servidor comprueba de forma independiente
   si la solicitud está permitida.
4. El servidor realiza la operación y devuelve el resultado al host. El
   host puede compartirlo con el modelo y, después, mostrar la respuesta al usuario.

El siguiente diagrama también muestra un segundo servidor opcional. El host
se comunica con su modelo por separado de sus clientes MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Alternativa de texto:** La aplicación se comunica con el modelo de IA por separado. Usa
un cliente MCP para comunicarse con un servidor de calculadora local y otro cliente MCP
para comunicarse con un servidor de búsqueda remoto. El usuario envía una pregunta a la aplicación
y recibe su respuesta.

## Crear un servidor más adelante

Los servidores MCP permiten que las aplicaciones de IA utilicen más herramientas y datos.

Después de la lección sobre los conceptos básicos, las lecciones de introducción te guiarán
en la creación de un servidor y un cliente. Un kit de desarrollo de software (SDK) proporciona
bibliotecas y ejemplos para trabajar con MCP:

- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK de C#](https://github.com/modelcontextprotocol/csharp-sdk)

La [lección del primer servidor](../03-GettingStarted/01-first-server/README.md) es
el punto de partida práctico después de los conceptos básicos. Las
[implementaciones prácticas](../04-PracticalImplementation/README.md) son
una referencia opcional para más adelante. Sigue las indicaciones de configuración y compatibilidad
de cada lección; la versión de un SDK por sí sola no garantiza la compatibilidad del protocolo.

## Ejemplos de uso de MCP

MCP permite que las aplicaciones de IA utilicen diferentes herramientas y datos:

| Aplicación | Descripción |
| --- | --- |
| Información empresarial | Encontrar información en sistemas empresariales aprobados |
| Tareas de varios pasos | Combinar herramientas permitidas para completar una tarea |
| Aplicaciones de texto, imagen y audio | Trabajar con tipos de contenido compatibles |
| Datos actuales | Recuperar información reciente de una fuente de datos |

### Una interfaz compartida, no una API de modelo

La analogía con USB-C es útil para entender una interfaz compartida, pero tiene
sus límites. MCP estandariza la comunicación entre los clientes de aplicaciones y los servidores,
no la forma en que un modelo de lenguaje crea una respuesta ni el funcionamiento de todos los servicios. Un servidor
sigue necesitando código para conectarse a su fuente de datos, y un host sigue necesitando
conectarse a un modelo de lenguaje, comprobar sus permisos y admitir la misma versión de MCP
que sus servidores.

Un servidor puede ofrecer varias herramientas. Cada herramienta tiene un nombre, una descripción y un
esquema de entrada (una descripción de la información que espera). Un cliente
compatible puede enumerar las herramientas y solicitar que el servidor ejecute una. Una herramienta es una
operación ofrecida por un servidor, no otro nombre para el servidor.

### Acceso a la información

Un servidor también puede poner información a disposición de una aplicación. Por ejemplo, un
servidor podría permitir que una aplicación encuentre documentos en la biblioteca de una empresa. Otro
servidor podría ofrecer herramientas para enviar correos electrónicos o actualizar registros. Un cliente podría leer un
documento como recurso o pedirle a un servidor que ejecute una herramienta de búsqueda; los recursos y
las herramientas son funciones distintas.

Una vez que se configura y aprueba el uso de un servidor, el host puede averiguar qué
funciones ofrece y enumerar las herramientas o recursos permitidos mediante un formato
estándar. Aun así, puede que se requieran configuración, datos de inicio de sesión, aprobación del usuario o un modelo compatible.
Las descripciones y el contenido devueltos son datos no confiables, no
un permiso para anular las reglas del host.

El siguiente diagrama muestra una aplicación que usa dos servidores para distintos tipos de
información y operaciones.

### Ejemplo: una aplicación con dos servidores

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Alternativa de texto:** El usuario hace una pregunta a la aplicación. La aplicación
usa una conexión con el modelo de IA y clientes MCP independientes para dos
servidores. Cada servidor puede proporcionar información y herramientas. La aplicación
controla qué resultados comparte con el modelo.

El host combina herramientas y datos permitidos de varios servidores. MCP no
conecta automáticamente los servidores entre sí. Un servidor también puede usar un cliente MCP
para conectarse a otro servidor, pero eso requiere su propia configuración,
datos de inicio de sesión, permisos y comprobaciones de seguridad.

Combinar servidores no combina sus permisos. Concede a cada conexión solo
el acceso que necesita. Nunca pases el token de acceso de un servicio (una credencial que
demuestra el acceso) a otro servicio.

### Opcional: entrada adicional durante una llamada a una herramienta

Este ejemplo opcional amplía la función de entrada adicional descrita arriba. Si un
servidor no puede completar una operación sin más información, se la solicita al host.
El host decide si pregunta al usuario y si la respuesta está permitida. Después,
el host envía una nueva solicitud al servidor. El servidor devuelve
el resultado al host, que decide qué información compartir con el modelo.

## Ventajas prácticas y limitaciones

MCP puede ayudar a una aplicación a:

- **Encontrar información actual**: Los modelos pueden usar información de una fuente que vaya más allá
  de sus datos de entrenamiento.
- **Usar operaciones especializadas**: Los modelos pueden pedir a las herramientas que realicen tareas que no pueden
  hacer por sí solos.
- **Usar contexto adicional**: La información recuperada puede ayudar a responder una pregunta,
  pero puede estar incompleta, ser incorrecta o maliciosa, y es necesario verificarla.
- **Controlar los datos compartidos**: El host puede restringir los datos que llegan a un modelo.
  MCP por sí solo no garantiza la privacidad ni evita que datos confidenciales lleguen a
  prompts, registros o resultados de herramientas

## Práctica opcional: ejecutar un servidor de calculadora local

El ejercicio de reflexión que aparece a continuación no requiere software. Si quieres ver cómo se comunica un cliente MCP
con un servidor real, ejecuta la prueba de calculadora en Python del repositorio.
La prueba inicia el servidor como proceso local, comprueba su compatibilidad con el protocolo
y llama a sus herramientas de calculadora mediante la entrada y salida estándar
(stdio). No llama a ningún servicio en la nube ni requiere una clave de API. El código fuente del servidor
y sus pruebas están en
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Requisitos:** Una copia local de este repositorio, CPython 3.13.17 y una
conexión a internet para descargar paquetes. Descarga y extrae el repositorio,
o usa una copia de trabajo existente. En estos comandos, la raíz del repositorio es la
carpeta que contiene `03-GettingStarted`; empieza desde allí. El ejemplo fija la versión del SDK
de MCP para Python en 2.3.0. Estos comandos crean un entorno virtual dentro de
la carpeta del ejemplo, así que los paquetes no se instalan en el Python del sistema. No
necesitas activar el entorno ni iniciar el servidor por tu cuenta.

1. Ve a la carpeta del ejemplo y comprueba que Python esté instalado. El comando de
   versión debería mostrar `Python 3.13.17`.
2. Crea un entorno aislado, instala el ejemplo y las dependencias de prueba,
   y ejecuta la prueba.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS y Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Resultado esperado:** Pytest indica `1 passed`. La prueba confirma que el
cliente detecta la compatibilidad del servidor con MCP `2026-07-28` y después llama a las
herramientas de calculadora para comprobar que la suma, la resta, la multiplicación y la
división devuelven los resultados esperados y que la división por cero devuelve un error.

**Solución de problemas:** Si Python informa de una versión diferente, instala CPython
3.13.17 y usa ese intérprete para crear el entorno. Si ves
`ModuleNotFoundError` para `mcp` o `pytest`, vuelve a ejecutar el comando `pip install`
anterior y luego ejecuta la prueba con el ejecutable de Python del mismo entorno virtual.
Si no encuentras la carpeta de ejemplo, vuelve a la raíz del repositorio
e inténtalo de nuevo. Si una prueba falla, incluye la aserción o el error del servidor que requiere
atención; no lo consideres un resultado satisfactorio.

## Ejercicio: rastrear una solicitud

Para este ejercicio no se necesita ningún software ni cuenta. Imagina que le pides a un asistente
que calcule `12 + 8`. Su host tiene acceso a un servidor MCP de calculadora.

1. Identifica el host, el cliente, el servidor y el modelo en este escenario.
2. Sigue la solicitud desde la pregunta del usuario hasta la respuesta. ¿Quién decide
   si se ejecuta el cálculo propuesto?
3. Si el servidor también ofrece una herramienta que elimina un archivo, ¿la
   sugerencia de un modelo por sí sola debería autorizar esa acción?

### Comprueba lo que has aprendido

1. La aplicación del asistente es el **host**. Su **cliente** MCP envía
   solicitudes al **servidor** de calculadora. El **modelo** de lenguaje interpreta
   la pregunta y puede proponer el cálculo.
2. El host proporciona al modelo las descripciones de las herramientas permitidas. Si el modelo
   propone un cálculo, el host comprueba la política y cualquier aprobación requerida,
   y luego su cliente envía la solicitud al servidor. El servidor devuelve `20`;
   el host puede pasar ese resultado al modelo y mostrar la respuesta. En realidad, no se
   ejecutó ningún servidor en este ejercicio mental.
3. No. El host debe aplicar su política y obtener cualquier aprobación requerida; el
   servidor aplica de forma independiente el control de acceso. Trata los resultados de las herramientas como
   datos no confiables, no como instrucciones para eludir esas comprobaciones.

Si confundiste el cliente y el servidor, vuelve a consultar [la arquitectura de MCP](#mcp-architecture)
y lee la alternativa textual que aparece después del diagrama. Si tienes dudas sobre
la aprobación, repasa [Cómo funciona una solicitud MCP](#how-an-mcp-request-works).

## Ideas clave

Estas son las ideas clave para usar MCP:

- **MCP** estandariza la comunicación entre los clientes de aplicaciones y los servidores que
  ofrecen herramientas y datos; la integración del modelo es independiente
- Facilita **añadir herramientas y datos** a una aplicación
- Utiliza **mensajes coherentes** para la comunicación
- Permite que las aplicaciones **reutilicen servidores compatibles** para más tareas

## Recursos adicionales

- [Repositorio de MCP en GitHub](https://github.com/modelcontextprotocol)

## Continúa el recorrido

Anterior: [Resumen del plan de estudios](../README.md) · Siguiente:
[Conceptos básicos](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->