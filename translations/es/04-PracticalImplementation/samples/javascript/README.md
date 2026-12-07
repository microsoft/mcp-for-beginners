# Servidor práctico de JavaScript

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa Node.js `26.14.0`, `@modelcontextprotocol/server` y el cliente de pruebas `2.4.0`,
y Zod `4.6.7`. Esta es una opción de la
[lección de implementación práctica](../../README.md), con una duración estimada de 60–120
minutos, sin contar la configuración ni las descargas. Debes conocer los conceptos básicos de JavaScript y las herramientas de MCP.
Ejecutarás el servidor, probarás una herramienta y un recurso e identificarás qué
respuestas son simuladas.
El SDK es la biblioteca que se usa para crear el servidor. Una plantilla de recurso define
direcciones con una parte variable; la validación de esquemas comprueba que los argumentos de las herramientas
tengan la estructura esperada. Un evento de supervisión es un mensaje que el programa emite
para registrar lo ocurrido.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) muestra una herramienta de completado, un recurso
`search://{query}` con plantilla, validación de esquemas y eventos de supervisión locales.
El identificador del modelo es `demo-model`: las respuestas, los recuentos de tokens y las demoras son
simulados. No se contacta a ningún proveedor de IA ni de búsqueda, y este no es un ejemplo de generación
en streaming. Los tokens son fragmentos de texto que usa un modelo; los recuentos de tokens de este ejemplo
son simulados, no mediciones del uso del modelo.

## Instalar y ejecutar

Desde este directorio:

```powershell
npm ci
npm start
```

El servidor espera a un cliente mediante la entrada/salida estándar (stdio). No escribas
comandos del shell en él. Los registros se envían a la salida de error estándar (stderr); la salida estándar
(stdout) se reserva para los mensajes MCP.
Pulsa Ctrl+C para detener el servidor. Para probarlo sin Inspector, deténlo
y ejecuta la suite de pruebas compartida que aparece a continuación; la suite inicia su propio servidor.

La implementación usa los métodos `registerTool` y `registerResource`
del SDK. `serveStdio` inicia la comunicación con el protocolo actual y
rechaza las conexiones iniciadas con versiones anteriores. Una lista de versiones compatibles por sí sola
no determina cómo se envían los mensajes.

## Ejecutar las pruebas de protocolo compartidas

La suite inicia tanto este servidor como la variante compilada en TypeScript:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

La detección permite que un cliente averigüe qué admite el servidor. Las cuatro pruebas
comprueban la detección real, la herramienta de completado, las entradas no válidas del modelo,
las plantillas y lecturas de recursos, la coherencia del listado de herramientas, los metadatos de solicitudes y
caché, las versiones no compatibles y la ausencia de negociaciones iniciales antiguas. Los metadatos de caché
describen si un resultado puede almacenarse y reutilizarse.
Usan el SDK oficial real y mensajes stdio sin procesar, no un protocolo simulado.
Se esperan cuatro pruebas aprobadas y ningún fallo. Si `npm ci` falla, comprueba la versión de Node y
la conexión al registro de paquetes. Si la suite no encuentra la compilación de TypeScript,
repite sus pasos de instalación y compilación antes de ejecutar `npm test`.

## Inspeccionar el servidor

Sigue primero la [configuración de Inspector CLI](../../README.md#inspector-cli-setup).
Desde este directorio:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

De lo contrario, los comandos de Inspector ad hoc usan por defecto la era del protocolo heredado.
Este ejemplo no tiene un receptor remoto ni una implementación de OAuth. OAuth es un
marco de trabajo para conceder acceso a servicios; aquí, el límite de confianza es el
proceso local que inicia el servidor.

## Comprobar y continuar

Busca el registro de `completion` en [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). ¿Qué devuelve
sin contactar con un modelo?

El servidor valida las entradas de las herramientas y proporciona una plantilla de recurso; tanto sus
respuestas de completado como las de búsqueda son simuladas. Vuelve al
[ejercicio de la lección](../../README.md#exercise) o prueba la
[paginación](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->