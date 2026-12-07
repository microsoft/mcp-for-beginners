# Núcleo sin estado en TypeScript

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende sobre negociación moderna, metadatos por llamada, identificadores explícitos y
enrutamiento por turnos. Lee la [lección y la advertencia sobre identidad solo local](../../README.md)
antes de ejecutar el modo HTTP.

## Requisitos previos y configuración

Usa Node.js 26.14.0 y Python 3.13.17 para el ejecutor de pruebas de la biblioteca estándar.
En este directorio:

```powershell
npm ci
npm run build
```

Los paquetes modularizados de cliente/servidor/núcleo están fijados en la versión 2.4.0, el adaptador de Node en
la 2.1.2, Zod en la 4.6.7 y TypeScript en la 6.0.3. El nivel mínimo de compatibilidad del SDK modular
es 2.0.0; el ejemplo usa el objetivo más reciente del repositorio.

La sobrescritura `cross-spawn` fija el commit de la versión 7.1.1 de upstream
`f408280b07671b1c24d22c7282259016da80403a`, siguiendo la convención del repositorio
para la dependencia parcheada de creación de procesos en Windows. npm verifica la
integridad del archivo del lockfile; no se necesita omitir la verificación TLS.

## Ejecutar

```powershell
npm run client
```

El cliente prueba un servidor STDIO real con negociación automática solo para versiones modernas.
Espera el descubrimiento, los dos nombres de herramientas y un resultado que contenga `guide`.

Para HTTP, mantén este servidor en ejecución:

```powershell
npm start -- --http
```

En otra terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Espera `guide` en el resultado. Las pruebas verifican que la réplica devuelta difiere
de la réplica de creación. Detén el servidor con Ctrl+C.

## Verificar

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Espera cinco pruebas aprobadas de `test_protocol.py`, luego una prueba aprobada de
el compartido `test_transcript.py` y dos herramientas enumeradas. Las pruebas inician y detienen
sus propios servidores. El origen de la API y los límites de la evidencia se detallan en la [lección](../../README.md#inspector-and-source-provenance).

## Por qué el servidor envuelve el transporte stdio

La especificación dice que un servidor **DEBE** responder a una solicitud cuya versión de protocolo
no implemente con `UnsupportedProtocolVersionError` (`-32022`), y que
acepta o rechaza cada solicitud de forma independiente
([Negociación de la versión del protocolo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
`serveStdio` del SDK 2.4.0 comprueba la versión solo cuando se abre la conexión.
Después de la primera solicitud moderna, deja pasar las solicitudes posteriores sin comprobarlas.

Por lo tanto, `server.ts` pasa un transporte pequeño de `VersionCheckedStdio` a
`serveStdio`. Devuelve `-32022` para cualquier solicitud que indique una versión no compatible
y reenvía todo lo demás. El paso correspondiente de la transcripción compartida
`unsupported-version` falla sin esto. El controlador HTTP ya comprueba cada
solicitud, así que no necesita una envoltura. La
[tarjeta de migración de TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
contiene los detalles.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->