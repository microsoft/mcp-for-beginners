# Ejemplo de autorización CIMD

Esta lección está dirigida a [la especificación MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Laboratorio avanzado opcional. Tiempo estimado:** 60–120 minutos, sin contar la configuración,
las descargas, la configuración del proveedor y el aprovisionamiento en la nube. Completa la
[lección de seguridad](../../README.md), [autenticación simple](../../../03-GettingStarted/11-simple-auth/README.md),
y primero la [lección de OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
Este laboratorio requiere un proveedor de autorización externo compatible y un
endpoint HTTPS público; las pruebas locales no lo requieren.
Los [términos avanzados](../../README.md#terms-for-the-advanced-references)
definen JWT, PKCE y conceptos de autorización relacionados.

Esta muestra en TypeScript compara dos formas en que un cliente OAuth puede obtener una identidad
antes de acceder a un servidor MCP protegido:

- **Documentos de metadatos de ID de cliente (CIMD)** usan una URL HTTPS estable como el
  `client_id`. Este es el mecanismo preferido para clientes y servidores de autorización
  que no tienen una relación preexistente.
- **Registro dinámico de clientes (DCR)** solicita al servidor de autorización que genere
  un ID de cliente opaco en tiempo de ejecución. MCP `2026-07-28` conserva DCR solo por
  compatibilidad con versiones anteriores.

La muestra utiliza el SDK estable MCP TypeScript v2 y el modelo de solicitud sin estado
MCP `2026-07-28`. Está diseñada para un servidor de autorización OAuth 2.1/OpenID
Connect externo como Auth0. El servidor MCP es un servidor de recursos:
valida tokens de acceso pero no autentica usuarios ni emite
tokens.

**Objetivo:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript server/client/core **2.4.0**, adaptador Node **2.1.2**, y adaptador Express
**2.0.2**. El servidor rechaza tráfico legado; los clientes de prueba fijan la
revisión en lugar de habilitar el retroceso automático a legado. Siga los
[requisitos de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y las [mejores prácticas de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Objetivos de aprendizaje

Al completar esta muestra, podrás:

- Explicar por qué CIMD se prefiere frente a DCR para nuevos clientes MCP.
- Publicar un documento CIMD válido para un cliente nativo público.
- Configurar un servidor de recursos MCP para descubrimiento OAuth y validación de JWT.
- Poner en práctica CIMD y DCR con el mismo servidor MCP y servidor de autorización.
- Hacer cumplir un alcance OAuth dentro de una herramienta MCP.
- Identificar qué responsabilidades pertenecen al cliente, al servidor de recursos y al
  servidor de autorización.

## Arquitectura

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

El servidor de autorización elige y valida el mecanismo de registro.
El servidor MCP solo ve la reclamación `client_id` verificada resultante. Una URL HTTPS
con una ruta tiene la forma de identificador CIMD; eso no prueba que el proveedor
validó un documento de metadatos. Un ID opaco no es suficiente para probar DCR porque un
cliente pre-registrado también puede usar un ID opaco; la opción
`DCR_CLIENT_ID_PREFIX` proporciona una pista de demostración específica del proveedor.

## Prioridad de registro

Los clientes MCP que soportan todos los mecanismos deberían usar este orden:

1. Usar información de cliente pre-registrada cuando ya esté disponible.
2. Usar CIMD cuando el servidor de autorización anuncie
   `client_id_metadata_document_supported: true`.
3. Usar DCR solo como recurso cuando el servidor anuncie un
   `registration_endpoint`.
4. Pedir al usuario la información de cliente pre-registrada cuando ninguna de las anteriores esté
   disponible.

## Estructura del proyecto

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Requisitos previos

- Node.js **26.14.0 LTS** o posterior. Los scripts usan `--env-file` y `--import`.
- Un servidor de autorización OAuth 2.1/OpenID Connect que admite:
  - Flujo de código de autorización con PKCE S256.
  - Metadatos de recursos protegidos de OAuth e indicadores de recursos.
  - Tokens de acceso JWT y un endpoint JWKS.
  - CIMD, además de DCR si quieres comparar la alternativa heredada.
- MCP Inspector **2.18.0** o cualquier otro cliente MCP explícitamente moderno `2026-07-28` .
- Una URL HTTPS pública para el documento CIMD. Un túnel de desarrollo es adecuado
  para el laboratorio; usa un dominio estable en producción.

## Instalar y probar

Desde la raíz del repositorio, entre en el directorio de la muestra:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

En PowerShell, use `cd 02-Security\samples\cimd-dcr-auth` en su lugar. Luego ejecute:

```bash
npm ci
npm run build
npm test
```

Las pruebas usan claves de firma locales efímeras, un emisor de prueba de loopback y la
misma aplicación HTTP y verificador JWT utilizados por `npm start`. No necesitan una
cuenta de servidor de autorización. Una ejecución exitosa finaliza sin pruebas fallidas.
Las pruebas cubren:

- Forma del documento CIMD y restricciones de URL.
- Clasificación correcta de URL y IDs de cliente opacos.
- Manejo de solicitudes y respuestas DCR.
- Rechazo de endpoints DCR no-loopback inseguros.
- Validación de firma JWT, emisor, audiencia, expiración, ID de cliente y alcance.
- Descubrimiento y ambas herramientas sobre HTTP real, sin cabeceras de handshake o de sesión.
- `resultType`, pistas de caché privadas, cabeceras HTTP requeridas y `-32022` errores.
- Comprobaciones Host/Origin, análisis de Bearer, rechazo de tokens y aumento de alcance HTTP `403`.
- Intercambio de código de autorización S256 con RFC 8707 `resource` y credenciales
  vinculadas al emisor usando el cliente SDK oficial. El fixture simula el consentimiento del usuario;
  esto no es una prueba de inicio de sesión interactivo en navegador o con un proveedor real.
- Comprobaciones RFC 9207 antes del intercambio de código, incluyendo un presente `iss` sin
  anuncio y un `iss` ausente cuando se anuncia soporte.
- Nuevo registro tras seleccionar un servidor de autorización diferente.

El fixture no obtiene una URL CIMD pública ni implementa un servidor de autorización de producción.
El alojamiento público de documentos HTTPS y el consentimiento de su proveedor,
validación CIMD, políticas de refresh-token y configuración del panel aún requieren
verificación manual.

### Integración con Inspector

Establezca `INSPECTOR_CLI` a la ruta absoluta de un Inspector instalado o compilado desde el código fuente
punto de entrada de la CLI de Inspector 2.18.0 y, a continuación, ejecute:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Esto inicia servicios de loopback aislados, ejecuta el Inspector real con
`--transport http --protocol-era modern --connect-timeout 15000`, enumera las
herramientas, llama a ambas herramientas con un JWT de prueba verificado y apaga todo.
No usa su estado OAuth guardado.

## Configurar el servidor de autorización

Los nombres exactos de los controles varían según el proveedor. Configure estas capacidades:

1. Cree una API o servidor de recursos cuyo identificador coincida exactamente con su URL MCP
   incluyendo `/mcp`, por ejemplo `http://127.0.0.1:3001/mcp`.
2. Use tokens de acceso RS256 e incluya una reclamación `client_id` o `azp`.
3. Añada el permiso o alcance `tool:greet`.
4. Habilite el flujo de código de autorización con PKCE S256 para clientes nativos públicos.
5. Habilite los Documentos de metadatos de Client ID.
6. Solo para la comparación, habilite el Registro dinámico de clientes.
7. Asegúrese de que los metadatos del servidor de autorización anuncien:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` cuando DCR esté habilitado
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` cuando las respuestas
     incluyan RFC 9207 `iss`

### Ejemplo de Auth0

Para Auth0, habilite el registro de documentos de metadatos de Client ID, el registro dinámico
de aplicaciones OIDC y la compatibilidad con Resource Parameter. Cree una API
cuyo identificador sea la URL MCP exacta y añada el permiso `tool:greet`.
Permita que el usuario de prueba y los clientes de terceros soliciten ese permiso.

Los paneles de proveedores y la disponibilidad de funciones cambian con el tiempo. Revise la
documentación del proveedor antes de usar estas configuraciones fuera de este laboratorio.

## Configurar la muestra

Cree `.env` a partir del ejemplo:

```powershell
Copy-Item .env.example .env
```

En shells compatibles con bash:

```bash
cp .env.example .env
```

Establezca estos valores:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Detalles importantes:

- `AUTHORIZATION_SERVER_ISSUER` debe coincidir exactamente con `issuer` en los metadatos
  del servidor de autorización descubierto, incluyendo cualquier barra final.
- `MCP_SERVER_URL` debe coincidir con la audiencia del token de acceso.
- `CLIENT_METADATA_URL` debe usar HTTPS, contener una ruta no raíz, y ser la
  URL pública que sirve la ruta de metadatos. Las cadenas de consulta y fragmentos son
  rechazados para que la ruta y `client_id` permanezcan idénticos.
- `OAUTH_REDIRECT_URIS` es una lista de permitidos separada por comas. El valor por defecto es la MCP
  Inspector loopback callback.
- `DCR_CLIENT_ID_PREFIX` es opcional y específico del proveedor. Déjelo vacío cuando
  su proveedor no tenga un prefijo DCR fiable.

## Publicar el documento CIMD

Inicie un túnel que reenvíe su origen HTTPS público a `127.0.0.1:3001`.
Establezca `CLIENT_METADATA_URL` a ese origen más `/client-metadata.json`, luego ejecute:

```bash
npm run build
npm start
```

Verifique ambos documentos de descubrimiento:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

El endpoint de salud devuelve `{"status":"ok"}`; los endpoints de metadatos devuelven
JSON. Verifique el `client_id` en los metadatos del cliente y el identificador del recurso
en los metadatos del recurso protegido con sus URLs configuradas.

El `client_id` devuelto por la URL de metadatos HTTPS pública debe ser idéntico byte por byte
a esa URL. El servidor de autorización debe validar el documento y
su URI de redirección antes de emitir un token.

> [!NOTE]
> The sample hosts the client document and MCP resource server in one process
> para mantener el laboratorio pequeño. En producción, el cliente MCP posee y aloja su CIMD
> documento de forma independiente al servidor de recursos.

## Comparar CIMD y DCR

Inicie MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Usa Streamable HTTP y conéctate a `http://127.0.0.1:3001/mcp`.
Usa Inspector 2.18.0 en **el modo moderno** de protocolo; no selecciones el modo automático de
respaldo heredado. Si el registro aún no ha publicado la versión 2.18.0, usa la
[fuente oficial de lanzamientos](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
en lugar de sustituirlo por una versión anterior de Inspector.

### CIMD (Preferido)

1. Introduzca el `CLIENT_METADATA_URL` público como el ID de cliente OAuth.
2. Solicite `tool:greet` más cualquier alcance de identidad requerido por su proveedor.
3. Complete el inicio de sesión y el consentimiento.
4. Llame a `registration-info`. Informa `mechanism: "cimd"`.
5. Llame a `greet` con `{"name":"Ada"}`. Con `tool:greet`, su resultado de texto es
   `Hello, Ada.`. Sin ese alcance, el servidor desafía la solicitud en su lugar.

### DCR (Retroceso de compatibilidad)

1. Borre el estado OAuth guardado de Inspector.
2. Deje el ID de cliente OAuth vacío para que Inspector pueda usar el
   `registration_endpoint`.
3. Complete el inicio de sesión y el consentimiento.
4. Llame a `registration-info`.
5. Si `DCR_CLIENT_ID_PREFIX` coincide con los IDs generados por el proveedor, la herramienta
   informa `mechanism: "dcr"`; de lo contrario informa correctamente
   `opaque-client-id`.

También puede demostrar la solicitud de registro directamente:

```bash
npm run build
npm run register:dcr
```

La utilidad auxiliar imprime el ID de cliente devuelto pero nunca muestra un secreto de cliente.
Trate cualquier secreto devuelto como sensible y almacénelo en un almacén de secretos apropiado.

## Solución de problemas

- **Variable de entorno faltante:** Verifique `.env` frente a `.env.example` y
  reinicie el servidor. No comparta tokens o secretos al pedir ayuda.
- **Desajuste de issuer o audiencia:** Compare exactamente el issuer configurado,
  incluyendo la barra final, con los metadatos del proveedor. La audiencia del token
  debe coincidir con `MCP_SERVER_URL`, incluyendo `/mcp`.
- **Alcance insuficiente:** Solicite `tool:greet` al proveedor y obtenga un
  nuevo token antes de llamar a `greet`.
- **CIMD no se obtiene:** Verifique que la URL pública de metadatos HTTPS sea
  accesible por el proveedor y coincida exactamente con su `client_id` devuelto.
  El soporte del proveedor y los ajustes de consentimiento varían.
- **Paquete Inspector no disponible:** Use la versión fuente oficial enlazada
  arriba; el conjunto de pruebas local no requiere Inspector.

Detenga el servidor con Ctrl+C y pare el túnel de desarrollo cuando haya terminado.

## Herramientas

| Herramienta | Alcance requerido | Propósito |
| --- | --- | --- |
| `registration-info` | Cliente verificado | Informar el tipo de ID de cliente |
| `greet` | `tool:greet` | Demostrar autorización por herramienta |

## Notas de seguridad

- Valide las firmas JWT a través del endpoint JWKS del servidor de autorización.
- Requiera coincidencias exactas de issuer y audiencia.
- Requiera reclamaciones de expiración y ID de cliente.
- Nunca acepte un token emitido para un recurso distinto.
- Nunca transmita el token MCP a una API descendente.
- Mantenga las credenciales DCR vinculadas al issuer que las creó.
- Indexe tokens y registros por issuer; vuelva a registrar al cambiar
  servidores de autorización. Antes de intercambiar un código, compare cualquier
  `iss` presente exactamente con el issuer registrado antes de redirigir, incluso si no fue
  anunciado. Rechace un `iss` ausente cuando los metadatos anuncien soporte.
- Validar los URIs de redirección CIMD con coincidencia exacta.
- Aplicar controles SSRF cuando un servidor de autorización recupere URLs de CIMD.
- Aplicar la política de dirección resuelta y de redirección para las recuperaciones OAuth/CIMD, con
  tamaños de respuesta/tiempos de espera acotados y egreso de red restringido. Este laboratorio local comprueba
  los esquemas de endpoint configurados y la identidad del emisor, no una política SSRF
  de propósito general para metadatos públicos arbitrarios.
- Utilizar HTTPS para los endpoints de autorización y metadatos fuera del loopback
  de desarrollo.
- No inferir DCR a partir de un client ID opaco a menos que el proveedor documente una
  convención de identificador fiable.

## Comportamiento actual en el protocolo

Cada solicitud transporta la versión de protocolo reservada, la información del cliente y las capacidades
en `_meta`. HTTP además requiere `MCP-Protocol-Version`, `Mcp-Method`,
y `Mcp-Name` para `tools/call`. El SDK suministra y valida estos campos.
Usar `server/discover`, no `initialize`; GET y DELETE devuelven `405`.
El servidor valida `Host` y un `Origin` presente, verifica cada JWT, y
desafía `greet` con `403 insufficient_scope` antes de la invocación cuando sea necesario.
`registration-info` todavía funciona con un token verificado que carece de `tool:greet`.

El SDK emite `resultType: "complete"` y por defecto asigna los resultados cacheables de discovery/list
a `ttlMs: 0`, `cacheScope: "private"`. Esta muestra anuncia solo herramientas
only: no se implementan recursos, avisos, suscripciones ni interacciones MRTR.
Para MRTR, manejadores de estado explícitos, aislamiento del sistema de archivos y registro por solicitud
orientación, consulte la [lista de verificación del módulo](../../README.md#secure-the-current-request-model).

### Notas heredadas

[Roots, Sampling, Logging y DCR están obsoletos, no eliminados](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
El asistente DCR opcional compara los mecanismos de registro; no habilita
el servicio del protocolo MCP heredado. Prefiera CIMD o el pre-registro para clientes nuevos.

## Referencias

- [Especificación de autorización MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Registro de cliente MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Mejores prácticas de seguridad MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Guía de autorización MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Registro dinámico de clientes OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Borrador del documento de metadatos de Client ID de OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Reconocimientos

El enfoque de enseñanza lado a lado se inspiró en
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Esta
muestra es una implementación original, neutral respecto al proveedor, construida con el oficial
MCP TypeScript SDK v2 para este plan de estudios.

## Lo que aprendiste

El servidor local valida tokens en cada solicitud y requiere `tool:greet`
para `greet`. CIMD y DCR son formas de identificar o registrar un cliente; ninguno
sustituye la validación de tokens o la autorización por el servidor de recursos.

## Continúa tu viaje

**Previous:** [Lección de seguridad](../../README.md) and
[Lección de OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Next:** [Seguridad de Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->