# Entrada de múltiples rondas de ida y vuelta en TypeScript

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende a usar auxiliares tipados de elicitación, estado firmado, entrada explícita del usuario y un reintento
con un ID nuevo. Lee los [límites de identidad y reproducción](../../README.md#protect-continuation-state).

## Requisitos previos y configuración

Usa Node.js 26.14.0 y Python 3.13.17 para el ejecutor de pruebas de la biblioteca estándar.
En este directorio:

```powershell
npm ci
npm run build
```

Los paquetes modulares de cliente/servidor/núcleo están fijados en 2.4.0, el adaptador de Node en
2.1.2, Zod en 4.6.7 y TypeScript en 6.0.3. El nivel mínimo de compatibilidad del SDK modular
es 2.0.0; este ejemplo usa el objetivo más reciente del repositorio.

La anulación `cross-spawn` fija el commit de la versión 7.1.1 del proyecto original
`f408280b07671b1c24d22c7282259016da80403a`, siguiendo la convención del repositorio
para la dependencia parcheada de generación de procesos en Windows. npm verifica la
integridad del archivo del archivo de bloqueo; no se necesita omitir TLS.

## Ejecutar

```powershell
npm run client
```

Se espera `input_required: original request has ended`. Escribe `brief` cuando
se te solicite. El array de contenido de `complete:` contiene `brief note about MCP`.
Repite con `decline` o `cancel`; se espera un resultado de error sin nota.

Para HTTP, mantén este servidor en ejecución:

```powershell
npm start -- --http
```

En otra terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

La interacción es la misma. Detén el servidor con Ctrl+C.

## Verificar

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Se esperan cinco pruebas aprobadas y la herramienta `preview_note`. Las pruebas inician y detienen
sus propios servidores. Inspector comprueba la detección; las pruebas del cliente del SDK ejercitan
todo el recorrido de ida y vuelta. Consulta [fuentes de API y pruebas](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->