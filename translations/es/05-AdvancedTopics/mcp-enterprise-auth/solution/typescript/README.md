# Laboratorio de autenticación empresarial: solución en TypeScript

> Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptación ejecuta el contrato principal del laboratorio dentro del proceso, con los mismos emisores locales,
audiencias e ID de cliente que la [solución en Python](../python/README.md). No
necesita el SDK de MCP, porque abarca la emisión y las comprobaciones de tokens, no un
transporte de MCP. Cada ejecución genera sus claves de firma, así que el repositorio no contiene
ninguna clave.

## Requisitos previos

- Node.js 26.14.0
- Sin recursos en la nube, cuentas ni acceso a la red

## Ejecutarlo

Desde esta carpeta, ejecuta:

```powershell
npm ci
npm run build
npm test
```

Se esperan `tests 13`, `pass 13` y `fail 0`. Para imprimir
el resumen de cada escenario sin tokens, ejecuta `npm start`.

## Qué demuestran las pruebas

Cada prueba termina con una auditoría, en `src/audit.ts`, que verifica cada token
emitido o aceptado y lanza una excepción si algún flujo amplió el acceso. Un flujo que debe
detenerse tampoco tiene una respuesta con token ni un resultado de herramienta.

| Criterio | Prueba |
| --- | --- |
| Tres audiencias distintas en el intercambio ID-JAG, y el servidor MCP rechaza un ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Un token de credenciales de cliente no tiene un sujeto de usuario y no puede llamar a una herramienta delegada por el usuario | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Se rechaza un token con una audiencia incorrecta, con un control cuya audiencia es correcta | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Alternativa a la delegación de usuario cuando no se anuncia EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Fallo limpio cuando se requiere EMA o no hay alternativa | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Una discrepancia de `iss` de RFC 9207 detiene al cliente antes de cualquier solicitud de token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Un token de actualización rechazado lleva a una nueva autorización con los mismos ámbitos | `handles a declined refresh token by re-authorizing with the same scopes` |
| No se envía ninguna solicitud `offline_access` cuando el AS no la incluye | `doesn't ask for offline_access when the AS doesn't list it` |
| Una actualización nunca agrega ámbitos | `never lets a refresh add scopes` |
| URL de metadatos con ruta en el orden de SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Las credenciales se identifican por emisor | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegación de usuario con PKCE, `resource` y autenticación reforzada | `user delegation steps up to notes:write and acts for Alice` |

Si quitas la comparación `iss` de `checkAuthorizationResponse` en
`src/client.ts`, fallan las dos pruebas de RFC 9207.

## Qué no se repite en esta adaptación

El laboratorio de Python también cubre estos aspectos, que esta adaptación no incluye:

- Los proveedores de autenticación del SDK de MCP para Python con las fixtures
- El registro de CIMD y DCR después de que el servidor se traslada, y `application_type` de DCR
- Las tablas de infracciones de claims de ID-JAG y de políticas de grupos de IdP
- Una prueba que envía encabezados `Mcp-Method` o `Mcp-Name` que no coinciden. El
  servidor de recursos los comprueba, pero ninguna prueba de esta adaptación envía una discrepancia.
- Las comprobaciones de coherencia entre la transcripción y el README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->