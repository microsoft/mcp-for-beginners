# Implementación práctica

[![Compila, prueba e implementa aplicaciones MCP](../../../translated_images/es/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Usa el código fuente versionado de abajo si el video muestra sintaxis antigua del SDK.

Este capítulo convierte los conceptos de MCP en herramientas, recursos, indicaciones y
clientes funcionales. Empieza con un ejemplo local, prueba su comportamiento de protocolo y luego
considera los controles adicionales que requiere una implementación remota.

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Tiempo estimado de práctica:** 60–120 minutos,
sin contar la configuración, las descargas ni el aprovisionamiento en la nube.

## Antes de empezar

Completa primero las lecciones sobre [pruebas](../03-GettingStarted/08-testing/README.md) e
[implementación](../03-GettingStarted/09-deployment/README.md).
Deberías poder ejecutar un servidor local, usar un cliente para llamar a una herramienta y
explicar por qué el acceso remoto requiere autenticación y autorización. Elige
un lenguaje que puedas leer; no necesitas instalar todos los entornos de ejecución.

Un **SDK** (kit de desarrollo de software) es un conjunto de bibliotecas para crear
software. **stdio** (entrada/salida estándar) permite que un cliente intercambie mensajes
con un proceso que inicia. Una **caché** almacena un resultado para reutilizarlo, si es necesario;
los metadatos de caché indican a un cliente si puede reutilizarlo y durante cuánto tiempo. Una
**puerta de enlace** se sitúa entre un cliente y un servidor y puede comprobar o enrutar solicitudes
de red.

## Objetivos de aprendizaje

Al finalizar esta lección, podrás:

- Implementar funciones de MCP con un SDK oficial.
- Depurar y probar interacciones reales entre cliente y servidor.
- Crear herramientas, recursos e indicaciones reutilizables.
- Diseñar un flujo de trabajo que combine varias herramientas.
- Explicar la paginación, el manejo de fallos y los límites de la implementación remota.

## Práctica: elige un ejemplo

1. Selecciona una fila y sigue sus instrucciones de configuración y prueba. Python es un
   buen punto de partida si quieres ver un servidor y un cliente juntos.
2. Localiza una herramienta registrada y sigue sus entradas desde la llamada del cliente
   hasta el resultado. Luego busca un recurso o una indicación, si el ejemplo ofrece alguno.
3. Ejecuta una prueba con entradas no válidas en las pruebas del ejemplo. Determina si el
   fallo es un error de validación, un error de herramienta o un problema de conexión.
4. Vuelve aquí para hacer el ejercicio y responder la comprobación de conocimientos de abajo.

Los archivos README de los ejemplos usan comandos de PowerShell; ejecútalos desde los
directorios indicados. La configuración y las dependencias varían según el lenguaje.

| Ejemplo | SDK de destino | Entorno de ejecución de destino | Enfoque |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK de .NET `10.0.404` | Servidor HTTP y orquestación local de Aspire |
| [Java](samples/java/containerapp/README.md) | SDK de Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integración con Spring y límites del proveedor |
| [JavaScript](samples/javascript/README.md) | Servidor/cliente modular `2.4.0` | Node.js `26.14.0` | Herramienta de completado, plantilla de recurso, eventos |
| [TypeScript](samples/typescript/README.md) | Servidor/cliente modular `2.4.0` | Node.js `26.14.0` | Contraparte tipada y pruebas de protocolo compartidas |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Herramientas, recursos, indicaciones, cliente completo |
| [Paginación](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Páginas de catálogo acotadas y cursores validados |
| [Caché](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Sugerencias `ttlMs` y `cacheScope`, modos de caché, almacenes compartidos |

Estos son objetivos de validación, no una promesa de que todos los hosts o
servicios externos admitan esta revisión. Las versiones de los SDK y las revisiones del protocolo son
números de versión distintos. Sigue la configuración y las pruebas de cada ejemplo.

Las herramientas de completado de Node y Python usan `demo-model` y respuestas simuladas.
No llaman a un proveedor ni demuestran la calidad, la latencia o el uso de tokens de un modelo
real. Cuando corresponde, las pruebas inyectan límites de proveedor; las llamadas
a la nube en vivo se verifican por separado.

Referencias oficiales:

- [Descripción general de los SDK](https://modelcontextprotocol.io/docs/sdk)
- [SDK de C#](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk)
- [Especificación actual](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementa las primitivas del servidor

**Los recursos** exponen contexto mediante URI. Enumera los recursos o las plantillas de recursos,
y luego lee una URI específica. El ejemplo de Python expone `models://` y una
plantilla `greeting://{name}`. El acceso a los recursos sigue requiriendo autorización cuando
los datos no son públicos.

**Las indicaciones** proporcionan mensajes reutilizables que una aplicación puede presentar a un
modelo. La indicación de Python `review_code` inserta el código proporcionado en una solicitud de revisión;
no ejecuta el código ni realiza la revisión por sí misma.

**Las herramientas** exponen operaciones invocables con esquemas de entrada. Un modelo puede proponer una
llamada, pero el host controla la ejecución, la aprobación del usuario y el acceso. Valida
los argumentos, autoriza la operación solicitada y devuelve un error visible si
falla. La validación del esquema por sí sola no autoriza una acción.

Lee el código fuente enlazado en lugar de copiar fragmentos antiguos de `.tool(...)`, inicialización,
o devoluciones de llamada del servidor al cliente. Los ejemplos de Node usan el registro modular del SDK
y el punto de entrada moderno `serveStdio`. El cliente de Python fija
la revisión y envía explícitamente la detección, evitando la caché sintética de detección fijada de su SDK.


## Prueba el comportamiento del protocolo

El protocolo moderno no usa `initialize`,
`notifications/initialized` ni `Mcp-Session-Id`. Cada solicitud incluye su
versión y los metadatos del cliente. Los servidores implementan `server/discover`, devuelven
metadatos del servidor y rechazan las revisiones no admitidas.

Las pruebas inician clientes y servidores reales. Algunas intercambian mensajes entre
procesos mediante stdio; otras envían solicitudes HTTP a una dirección de bucle local, que
permanece en tu propio equipo. Algunas pruebas también inspeccionan los mensajes originales,
incluido el tipo de resultado y los metadatos de caché, en lugar de limitarse a la vista
con formato de Inspector.

El conjunto de pruebas compartido de Node instala ambas variantes de lenguaje, compila TypeScript
y se ejecuta una vez desde JavaScript. El conjunto de pruebas de Python también inicia los programas de paginación
y caché. Consulta los archivos README para ver los comandos exactos.

Mantén los registros fuera de stdout en los servidores stdio. Diagnostica un fallo antes de volver a intentarlo;
reintentar una escritura sin una clave de operación de la aplicación ni una conciliación puede
repetir su efecto secundario. Una clave de operación es un identificador que la aplicación
usa para reconocer reintentos de la misma escritura; el servidor debe comprobarla y registrarla
para que esa protección funcione. Conciliar significa comprobar si la
escritura ya tuvo efecto antes de decidir qué hacer a continuación. Para listados más
grandes, sigue el [ejercicio de paginación](pagination/README.md).

## Configuración de Inspector CLI

Inspector es una herramienta opcional para enviar solicitudes a un servidor MCP. Estos
comandos compilan su interfaz de línea de comandos (CLI) a partir del código fuente oficial de `2.17.0`;
las pruebas de los ejemplos no la requieren.

En un directorio independiente para herramientas, con Node.js `26.14.0`:

```powershell
git clone https://github.com/modelcontextprotocol/inspector.git inspector-source
Set-Location inspector-source
git checkout --detach 2069a1a4d8c777360621f4c90c04017012bd5fae
npm ci --ignore-scripts --no-audit --no-fund
Push-Location clients\cli
npm ci --ignore-scripts --no-audit --no-fund
npm run build
$env:INSPECTOR_CLI = (Resolve-Path .\build\index.js).Path
node $env:INSPECTOR_CLI --version
Pop-Location
```

Vuelve al directorio del ejemplo elegido y ejecuta los comandos de CLI documentados.
Especifica siempre `--protocol-era modern`: de lo contrario, los comandos ad hoc usan legacy de forma predeterminada.
`--connect-timeout 15000` se expresa en milisegundos. Usa una sola opción
`--tool-arg` variádica para varios argumentos `key=value`.

Esto compila la CLI, no la aplicación web interactiva. Usa solo
datos de ejemplo no sensibles y revisa las dependencias antes de usar datos privados.

## Protege una implementación remota

Los ejemplos locales de stdio dependen de un inicio de proceso confiable. Poner uno detrás de un
receptor de red no añade automáticamente autenticación ni autorización.
Para Streamable HTTP, cada solicitud necesita encabezados `Mcp-Method` coincidentes y, cuando
sea necesario, encabezados `Mcp-Name`. Una puerta de enlace debe preservar el cuerpo y los metadatos
requeridos, validar o reenviar el desafío de autenticación adecuado y
no reintroducir el ID de sesión eliminado ni el flujo heredado `/sse`.

Azure API Management es un ejemplo de puerta de enlace. Puede aplicar directivas y
limitar las tasas de solicitudes, pero el servidor debe seguir comprobando que el token se haya emitido
para él y que quien realiza la llamada pueda ejecutar la operación solicitada. No pases directamente a un servicio posterior
un token destinado a otro recurso.
Elimina las credenciales y los cuerpos de solicitudes sensibles de los registros.

Usa este ejercicio de implementación después de que el ejemplo local supere las pruebas:

1. Selecciona el ejemplo HTTP y documenta su puerto, punto de conexión y entorno de ejecución reales.
2. Empaqueta el código fuente actual, no una plantilla externa heredada que se dé por
   compatible con el protocolo. Guarda los secretos en el almacén de secretos de la plataforma.
3. Configura HTTPS y la autorización antes de habilitar el acceso público. Comprueba que
   el token esté destinado a este servidor y conceda solo los permisos que
   necesita quien realiza la llamada.
4. Configura el manejo de solicitudes y encabezados de la puerta de enlace, y limita el tamaño de las solicitudes,
   el tiempo de ejecución y las tasas.
5. Desde un cliente SDK real, verifica la detección y una operación permitida a través de
   la puerta de enlace. Comprueba también que fallen los tokens ausentes, las audiencias incorrectas, los permisos
   insuficientes y los encabezados de método/nombre en conflicto.
6. Prueba la limpieza, la rotación de credenciales y la observabilidad sin registrar
   tokens ni contenido privado sin procesar.

Los ejemplos locales no configuran una implementación remota, un proveedor de identidad
ni una directiva de puerta de enlace. Verifica cada elemento por separado antes de exponer un servicio.
El aprovisionamiento de recursos puede generar costos; usa una suscripción de prueba y limpia los
recursos.

Consulta la [especificación de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y las [lecciones de seguridad](../02-Security/README.md) antes de implementar.

## Ejercicio

Diseña un flujo de trabajo para un problema de tu ámbito:

1. Identifica tres o cuatro operaciones útiles y los permisos que requieren.
2. Dibuja cómo interactúan el host, el proveedor del modelo, el cliente MCP y el servidor.
3. Implementa una operación usando el patrón real del SDK de un ejemplo ejecutable.
4. Añade una indicación que describa cómo usarla sin conceder autoridad adicional.
5. Prueba la ejecución correcta, las entradas no válidas, la denegación y una solicitud repetida.
6. Decide qué estado necesita un identificador explícito, una caducidad o una clave de operación.

## Comprueba lo que sabes

1. ¿En qué se diferencian una herramienta, un recurso y una indicación?
2. ¿Por qué la validación del esquema por sí sola no autoriza una llamada a una herramienta?
3. ¿Qué debe hacer un cliente con un cursor de paginación?

**Comprobación:** Una herramienta realiza una operación, un recurso proporciona contexto y una
indicación proporciona mensajes reutilizables. La autorización determina por separado si
quien realiza la llamada puede ejecutar la operación. Devuelve el cursor sin cambios
hasta que el servidor no devuelva ningún cursor siguiente.

## Resumen y próximos pasos

Has seguido una operación MCP local y considerado qué cambia en un límite de
red. Continúa con [paginación](pagination/README.md) y
[caché](caching/README.md) para hacer ejercicios opcionales específicos; luego aplica lo que
has aprendido en
[mejores prácticas](../08-BestPractices/README.md) y
[estudios de caso](../09-CaseStudy/README.md). Para una rama opcional más profunda, consulta
[temas avanzados](../05-AdvancedTopics/README.md).

**Lección anterior:** [Implementación de servidores MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->