# Calculadora de seguridad del contenido

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 y
LangChain4j 1.24.1. El cliente MCP selecciona explícitamente `2026-07-28`, sin
alternativa heredada.

Esta es una rama avanzada y opcional de la
[lección de implementación práctica](../../../README.md), con una duración estimada de 60–120
minutos, sin incluir la configuración, las descargas ni el aprovisionamiento en la nube. Debes sentirte
cómodo con Java, ejecutando un servidor HTTP MCP y usando variables de entorno.
Las pruebas sin conexión no necesitan recursos de Azure; el ejercicio web necesita una implementación de modelo de
Microsoft Foundry, un recurso de Azure Content Safety y un servidor de calculadora
en ejecución. Los servicios en la nube pueden generar cargos.

Seguirás una solicitud a través del filtrado, un modelo y una herramienta de calculadora, e
identificarás qué comprobaciones no sustituyen la autenticación ni la autorización.
LangChain4j es una biblioteca de Java que conecta el modelo con el cliente MCP. Un
punto de conexión es la dirección que usa la aplicación para acceder a un servicio. Una
implementación de modelo es un modelo disponible en un punto de conexión del servicio.

## Arquitectura del sistema

Este proyecto muestra una aplicación web que usa comprobaciones de seguridad del contenido antes de pasar las solicitudes de los usuarios a un servicio de calculadora a través del Protocolo de contexto de modelo (MCP).

![Diagrama de secuencia que muestra el filtrado de solicitudes, las llamadas a la calculadora y el filtrado de respuestas.](../../../../../../translated_images/es/plant.b079fed84e945b7c.webp)

El paso «Mostrar advertencia» del diagrama está incompleto para una respuesta no segura:
el análisis de seguridad que se muestra también incluye el texto de la respuesta señalada.

### Cómo funciona

1. **Entrada del usuario**: El usuario introduce una solicitud de cálculo en la interfaz web
2. **Filtrado de seguridad del contenido (entrada)**: La API de Azure Content Safety analiza la solicitud
3. **Decisión de seguridad (entrada)**:
   - Si el contenido es seguro (gravedad < 2 en todas las categorías), se envía a la calculadora
   - Si se señala que el contenido podría ser perjudicial, el proceso se detiene y se muestra una advertencia
4. **Integración con la calculadora**: LangChain4j procesa el contenido seguro y se comunica con el servidor MCP de calculadora
5. **Filtrado de seguridad del contenido (salida)**: La API de Azure Content Safety analiza la respuesta del bot
6. **Decisión de seguridad (salida)**:
   - Si la respuesta del bot es segura, se muestra al usuario
   - Si se señala que la respuesta del bot podría ser perjudicial, el campo de respuesta
     muestra una advertencia, pero el análisis de seguridad que se muestra sigue incluyendo el
     texto de la respuesta señalada
7. **Respuesta**: Los resultados (si son seguros) se muestran al usuario junto con ambos análisis de seguridad

## Usar el Protocolo de contexto de modelo con servicios de calculadora

Este proyecto muestra cómo usar el Protocolo de contexto de modelo (MCP) para llamar a servicios MCP de calculadora desde LangChain4j. La implementación usa un servidor MCP local en el puerto 8080 para proporcionar operaciones de calculadora.

### Configurar Azure Content Safety

Antes de usar las funciones de seguridad del contenido, debes crear un recurso de servicio de Azure Content Safety:

1. Inicia sesión en el [Portal de Azure](https://portal.azure.com)
2. Haz clic en «Crear un recurso» y busca «Content Safety»
3. Selecciona «Content Safety» y haz clic en «Crear»
4. Introduce un nombre único para el recurso
5. Selecciona tu suscripción y grupo de recursos (o crea uno nuevo)
6. Elige una región admitida (consulta la [disponibilidad de regiones](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) para obtener más información)
7. Selecciona un nivel de precios adecuado
8. Haz clic en «Crear» para implementar el recurso
9. Cuando se complete la implementación, haz clic en «Ir al recurso»
10. En el panel izquierdo, en «Administración de recursos», selecciona «Claves y punto de conexión»
11. Copia cualquiera de las claves y la URL del punto de conexión para usarlas en el siguiente paso

### Configurar variables de entorno

Configura el punto de conexión del modelo de Microsoft Foundry, la clave de API y el nombre de tu implementación
existente en el terminal desde el que iniciarás la aplicación. El siguiente
ejemplo es para PowerShell; sustituye los marcadores de posición localmente y nunca confirmes claves:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

En un shell POSIX, usa `export` en su lugar:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Para las funciones de seguridad del contenido, configura:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

La aplicación necesita credenciales válidas. Si faltan los ajustes de Content Safety,
se usan valores de marcador de posición, que no permiten la autenticación; si falta el
punto de conexión del modelo, la aplicación tampoco se iniciará. No pegues secretos en las solicitudes ni
compartas la salida del terminal que los contenga.

### Iniciar el servidor MCP de calculadora

En un terminal distinto, sigue las
[instrucciones del servidor de calculadora de Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
para compilar y ejecutar el servidor en localhost:8080. Déjalo en ejecución mientras usas
la aplicación. El cliente se conecta a `http://127.0.0.1:8080/mcp` mediante
HTTP transmisible.

## Descripción del proyecto

Este proyecto muestra la integración del Protocolo de contexto de modelo (MCP) con LangChain4j para llamar a servicios de calculadora. Entre sus funciones principales se incluyen:

- Uso de MCP para conectarse a un servicio de calculadora para realizar operaciones matemáticas básicas
- Comprobaciones de seguridad del contenido en dos capas, tanto en las solicitudes de los usuarios como en las respuestas del bot
- Integración con un modelo implementado de Microsoft Foundry mediante LangChain4j
- Uso del transporte HTTP transmisible para MCP (LangChain4j `StreamableHttpMcpTransport`)
- Compilado con Java 25 LTS, Spring Boot 4.1.2 y LangChain4j 1.24.1

## Compilar y probar

```powershell
mvn clean verify
```

Ejecuta esto desde `04-PracticalImplementation/samples/java/containerapp` y
espera el resultado `BUILD SUCCESS` de Maven. Si no se encuentra Maven o Java, comprueba las
versiones instaladas y el `PATH` del terminal; si fallan las descargas de dependencias, comprueba
la conexión al registro y vuelve a intentarlo después de diagnosticar el error.

Las pruebas sin conexión inician un servidor de prueba local y comprueban que el cliente MCP pueda
descubrir, enumerar y llamar a herramientas con la versión y los encabezados HTTP requeridos.
Otras pruebas sustituyen los servicios del modelo y de Content Safety por dobles de prueba,
para comprobar el filtrado de entrada y de salida sin Azure. La lista de herramientas de la
calculadora es fija; el cliente no se suscribe a los cambios en la lista de herramientas.

Microsoft Entra ID es el servicio de administración de identidades y acceso de Microsoft.
Las llamadas en vivo a Content Safety y al modelo de Microsoft Foundry, Entra ID y la
implementación de Azure requieren credenciales independientes y deben comprobarse por separado.
De forma predeterminada, la aplicación web se enlaza a `127.0.0.1`; revisa la autenticación y las
protecciones HTTP antes de exponerla fuera de tu máquina.

## Integración con Content Safety

El proyecto filtra tanto las entradas de los usuarios como las respuestas del sistema:

1. **Filtrado de entrada**: Se analizan todas las solicitudes de los usuarios para detectar categorías de contenido perjudicial, como incitación al odio, violencia, autolesiones y contenido sexual, antes de procesarlas.

2. **Filtrado de salida**: El sistema comprueba las respuestas generadas mediante los
   mismos filtros de seguridad del contenido. El análisis muestra el texto comprobado,
   incluidas las respuestas señaladas.

El filtrado reduce el riesgo, pero no garantiza que se detecte todo el contenido
perjudicial. Revisa las categorías y los umbrales del servicio para tu caso de uso.

## Cliente web

La aplicación incluye una interfaz web fácil de usar que permite a los usuarios interactuar con el sistema Content Safety Calculator:

### Funciones de la interfaz web

- Formulario sencillo e intuitivo para introducir solicitudes de cálculo
- Validación de seguridad del contenido en dos capas (entrada y salida)
- Comentarios en tiempo real sobre la seguridad de las solicitudes y las respuestas
- Indicadores de seguridad codificados por colores para facilitar la interpretación
- Diseño limpio y adaptable que funciona en diversos dispositivos
- Ejemplos de solicitudes seguras para orientar a los usuarios

### Usar el cliente web

1. Inicia la aplicación:
   ```sh
   mvn spring-boot:run
   ```

2. Abre el navegador y ve a `http://localhost:8087`

3. Introduce una solicitud de cálculo en el área de texto proporcionada (por ejemplo, «Calcula la suma de 24.5 y 17.3»)

4. Haz clic en «Enviar» para procesar la solicitud

5. Consulta los resultados, que incluirán:
   - El análisis de seguridad del contenido de tu solicitud
   - El resultado calculado (si la solicitud era segura)
   - El análisis de seguridad del contenido de la respuesta del bot
   - Cualquier advertencia de seguridad si se señaló la entrada o la salida

Para el ejemplo anterior, una respuesta correcta debería mostrar un resultado de `41.8`
y ambos análisis de seguridad. La redacción del modelo puede variar. Si no se inicia,
comprueba las variables de entorno y confirma que la calculadora está escuchando en
el puerto 8080. Si fallan el filtrado o las llamadas al modelo, comprueba el punto de conexión,
la implementación, las credenciales y el acceso al servicio correspondiente; no publiques las credenciales al
compartir errores. Pulsa Ctrl+C en cada terminal para detener ambos procesos locales.
Elimina todos los recursos en la nube creados únicamente para este ejercicio cuando termines.

## Comprobar y continuar

**Comprobación:** ¿Que la entrada pase el filtrado significa que la respuesta generada es segura
o que el usuario está autorizado a llamar a una herramienta? No. La aplicación filtra la
respuesta por separado, y el filtrado no concede permisos ni garantiza
la seguridad.

La aplicación filtra la solicitud, llama al modelo y a la calculadora para las entradas aceptadas
y filtra la respuesta. El ejemplo es una demostración local, no un
límite de seguridad para producción.
Vuelve al [ejercicio de la lección](../../../README.md#exercise) o continúa con las
[prácticas recomendadas](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->