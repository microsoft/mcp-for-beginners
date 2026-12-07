# Servidor práctico en TypeScript

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0` y Zod
`4.6.7`. Esta es una opción de la
[lección de implementación práctica](../../README.md), con una duración estimada de 60–120
minutos, sin contar la configuración y las descargas. Debes conocer TypeScript básico y las herramientas MCP.
Crearás y ejecutarás el servidor, probarás su herramienta tipada y su recurso, e
identificarás qué respuestas son simuladas.
El SDK es la biblioteca que se usa para crear el servidor. Una plantilla de recurso define
direcciones con una parte variable, y la validación comprueba los tipos de los argumentos de la herramienta.
Los eventos de supervisión son mensajes que emite el programa para registrar lo ocurrido.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demuestra el registro de herramientas tipadas, la validación,
los eventos de supervisión y la plantilla de recurso `test://{query}`. Su autocompletado `demo-model`
y los resultados de búsqueda son simulados; no se requieren credenciales de
proveedores. Las opciones de autocompletado no constituyen una implementación real de generación
de modelos ni de transmisión en flujo.

## Instalar, compilar y ejecutar

Desde este directorio:

```powershell
npm ci
npm run build
npm start
```

El servidor espera a un cliente a través de la entrada/salida estándar (stdio). Usa
`serveStdio` para iniciar el protocolo actual y rechazar conexiones
de versiones anteriores. Los registros se envían al error estándar (stderr), no a la salida estándar (stdout),
que transporta los mensajes del protocolo.
Pulsa Ctrl+C para detenerlo. Para probarlo sin Inspector, detenlo y ejecuta
las pruebas compartidas de abajo; estas inician su propio servidor.

## Probar ambas implementaciones de Node

La suite compartida está en
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Instala también su dependencia de cliente:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

La detección permite que un cliente conozca las funciones compatibles con el servidor. Las cuatro comprobaciones inician
ambos servidores y cubren la detección, las operaciones de herramientas y recursos, los modelos no válidos
y las versiones no compatibles. También inspeccionan los metadatos del
resultado y de la caché: los metadatos de la caché describen si un resultado puede
almacenarse y reutilizarse.
Se esperan cuatro pruebas aprobadas y ningún fallo. Si falta una dependencia, comprueba
que `npm ci` se haya completado correctamente en ambos directorios. Si falta la compilación, vuelve a ejecutar
`npm run build` en este directorio.

## Inspeccionar el servidor compilado

Sigue primero la [configuración de Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

El ejemplo no tiene un agente de escucha HTTP ni una implementación de OAuth. OAuth es un
marco de trabajo para conceder acceso a servicios. No expongas este transporte de subproceso
como un servicio remoto sin autenticación.

## Comprobar y continuar

Busca el registro tipado de `completion` en [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
¿Qué devuelve sin ponerse en contacto con un modelo?

El servidor usa el registro tipado de herramientas y valida las entradas. Sus resultados de
autocompletado y de recursos son simulados; no se contacta con ningún proveedor. Vuelve al
[ejercicio de la lección](../../README.md#exercise) o prueba la
[paginación](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->