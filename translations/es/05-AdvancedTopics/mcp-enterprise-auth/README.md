# ¿Quién emitió este token y para quién?

> Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cada token de acceso responde a dos preguntas: quién lo emitió y para quién es. En
este laboratorio ejecutarás en paralelo tres formas de obtener un token para un servidor MCP,
con fixtures locales. Luego leerás el emisor (`iss`), el sujeto
(`sub`) y la audiencia (`aud`) de cada token, y observarás cómo los servidores rechazan los tokens que
responden incorrectamente a cualquiera de las dos preguntas.

Piensa en un edificio de oficinas. Una **credencial de visitante** es delegación de usuario: recepción
la imprime para un invitado, para una planta, después de que el invitado inicia sesión. Un **pase para una
furgoneta de reparto** son credenciales de cliente: permite la entrada de un vehículo, pero no hay ninguna persona detrás
de él, así que no puede abrir la oficina de nadie. Una **credencial de empleado** emitida por la sede
central es Autorización Administrada por la Empresa (EMA): la sede central avala al
empleado, y recepción local intercambia esa carta por una credencial de planta. Nadie
usa directamente la carta de la sede central para abrir una puerta.

El laboratorio abarca dos extensiones de autorización Estables, un cambio en la forma en que los clientes
encuentran metadatos y las comprobaciones que impiden el uso indebido de los tokens:

- [Autorización Administrada por la Empresa](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Estable)
- [Credenciales de cliente de OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Estable)
- [Detección del servidor de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  para emisores con una ruta (SEP-2351)
- [Tokens de actualización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  que un servidor de autorización puede rechazar emitir (SEP-2207)
- Comprobaciones del emisor de la respuesta de autorización
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), y credenciales de cliente
  almacenadas por emisor

> [!IMPORTANT]
> Todo lo que se presenta aquí son fixtures didácticos. El proveedor de identidad, los servidores de autorización
> y los servidores MCP son objetos de Python que firman tokens con claves ES256 desechables
> y un reloj fijo. Las solicitudes nunca salen del proceso. No copies los
> fixtures a producción. En su lugar, usa tu proveedor de identidad y el SDK de MCP.

## Objetivos de aprendizaje

- Representar los tres flujos: delegación de usuario con código de autorización y PKCE,
  comunicación máquina a máquina (M2M) con la extensión de credenciales de cliente y el
  intercambio de una aserción de identidad por un token de acceso en EMA.
- Indicar el emisor, el sujeto y la audiencia de cada token de cada flujo, y
  explicar por qué el token de ID, el ID-JAG y el token de acceso tienen tres
  audiencias diferentes.
- Contrastar una identidad de servicio con un usuario delegado a través del proveedor de identidad
  empresarial (IdP).
- Detectar si un servidor de autorización no anuncia una extensión y recurrir
  al flujo básico o fallar de forma limpia.
- Construir las URL de metadatos para un emisor con una ruta, en el orden que requiere MCP.
- Gestionar un servidor de autorización que rechaza emitir un token de actualización,
  sin solicitar más acceso.
- Distinguir las tres comprobaciones del emisor: emisor de los metadatos, emisor de la respuesta de
  autorización y emisor del token de acceso.
- Mantener las credenciales de cliente indexadas por el emisor del servidor de autorización y registrarlas en
  el orden recomendado.

## Requisitos previos

Lee las secciones de OAuth de [Seguridad de MCP](../../02-Security/README.md). La
[lección sobre Entra ID](../mcp-security-entra/README.md) y la
[demostración de OAuth 2.0](../mcp-oauth2-demo/README.md) muestran un inquilino real y un servidor de autorización Spring.
Este laboratorio no necesita ninguno de los dos.

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Ninguno; TypeScript `6.0.3` para la compilación | [Solución en TypeScript](solution/typescript/README.md) |
| HTTP | Cualquier visor de Markdown | Ninguno | [Transcripciones](#run-the-lab) |

No se necesitan recursos en la nube, cuentas ni acceso a la red. El port de TypeScript
ejecuta el contrato básico con los mismos emisores locales. No repite
todas las pruebas de Python; consulta su README.

Dedícale entre 60 y 90 minutos.

## Conoce a las partes

| Parte | Identificador | Función |
| --- | --- | --- |
| IdP empresarial | `https://idp.example.com` | Inicia sesión de los usuarios y emite tokens de ID e ID-JAG |
| Servidor de autorización MCP, inquilino 1 | `https://auth.example.com/tenant1` | Emite tokens de acceso para ambos servidores MCP. Su emisor tiene una ruta. |
| Servidor de autorización MCP, inquilino 2 | `https://auth.example.com/tenant2` | Solo se usa cuando se cambia de lugar el servidor de notas |
| Servidor MCP A | `https://mcp.example.com/notes` | Herramientas de notas: `list_my_notes`, `create_note`, `index_stats` |
| Servidor MCP B | `https://mcp.example.com/reports` | Herramienta de informes: `nightly_summary` |
| Usuarios | `00u-alice` (finanzas), `00u-bob` (ventas) | La política empresarial concede a finanzas permisos de lectura y escritura, y a ventas solo de lectura |

Los clientes son `notes-desktop` (una aplicación de escritorio en la que inicia sesión un usuario),
`notes-agent` (un agente de IA avalado por el IdP empresarial) y dos servicios
sin usuario: `notes-indexer` y `nightly-report-bot`.

## Tres formas de obtener un token de acceso

### Delegación de usuario con código de autorización y PKCE

Este es el flujo básico de MCP. Alice usa una aplicación de escritorio. La aplicación dirige su navegador
al servidor de autorización MCP con un desafío PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) y un parámetro `resource`
([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) que indica el
servidor MCP. El token de acceso que se devuelve corresponde a Alice y a ese único
servidor.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Cuando `create_note` devuelve `403 insufficient_scope`, la aplicación ejecuta el
[flujo de autenticación reforzada](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
y solicita la unión de lo que pidió antes y lo que indica el desafío
(SEP-2350). Consulta la [transcripción 01](transcripts/01-user-delegation.md).

### Máquina a máquina con la extensión de credenciales de cliente

Una tarea nocturna no tiene usuario. Demuestra su propia identidad con una aserción de cliente
firmada ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) y usa
la concesión `client_credentials`. No hay navegador ni pantalla de consentimiento.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Consulta la [transcripción 02](transcripts/02-client-credentials.md). También muestra
`notes-indexer`, un segundo servicio que se autentica con un secreto de cliente.

### Autorización administrada por la empresa

Alice ya inició sesión en un agente de IA a través del IdP de su empresa, así que el agente
tiene su token de ID. El agente pide al IdP que intercambie ese token de ID por una
concesión de autorización JWT de aserción de identidad (ID-JAG) mediante un intercambio de tokens
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Luego presenta
el ID-JAG al servidor de autorización MCP con la concesión JWT bearer. Alice no ve
ninguna pantalla de consentimiento; la política del IdP decide qué puede hacer el agente.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Consulta la [transcripción 03](transcripts/03-enterprise-managed-authorization.md). Su
última solicitud envía el ID-JAG directamente al servidor MCP, que lo rechaza.

## Lee el emisor y la audiencia de cada token

### Emisores y audiencias en el intercambio de ID-JAG

Tres tokens, dos emisores, tres audiencias. Cada token solo sirve en el
siguiente salto. Las etiquetas son los valores reales de las claims del fixture, y una prueba
los compara con los tokens transmitidos.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- La audiencia del **token de ID** es el cliente de inicio de sesión único (`notes-agent-sso`). Demuestra que
  Alice inició sesión en el agente. No sirve para ningún otro lugar.
- La audiencia del **ID-JAG** es el emisor del servidor de autorización MCP. La especificación EMA
  dice que el intercambio de tokens `audience` "**DEBE** ser el identificador del emisor
  del servidor de autorización de recursos", y que el `resource`, si se establece,
  "**DEBE** ser el identificador de recurso del servidor MCP"
  ([sección 4 de EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- La audiencia del **token de acceso** es el servidor MCP. El servidor de autorización
  "**DEBE**" limitarlo "al servidor MCP identificado por la claim `resource`
  del ID-JAG" (sección 5.1 de EMA).

El servidor MCP solo acepta tokens `at+jwt`
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) de su propio
servidor de autorización, con él mismo como audiencia. Por eso nunca acepta
un ID-JAG, aunque Alice sea el sujeto de ambos.

### Emisores y audiencias en el contrato de credenciales de cliente

En M2M, el cliente emite su propia aserción y no hay ningún usuario.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

La extensión de credenciales de cliente indica que `iss` y `sub` de la aserción son el
ID de cliente, y que su `aud` es el identificador del emisor del servidor de autorización, "como
único valor", no la URL del punto de conexión del token
([Credenciales de cliente de OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
El fixture rechaza una aserción dirigida al punto de conexión del token y
también rechaza una aserción reutilizada.

### Todos los tokens del laboratorio

| Token | Emisor (`iss`) | Sujeto (`sub`) | Audiencia (`aud`) | Actúa en nombre de | Comprobado por |
| --- | --- | --- | --- | --- | --- |
| Token de acceso de delegación de usuario | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, a través de `notes-desktop` | Servidor MCP A |
| Aserción de cliente | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nadie. Demuestra la identidad del cliente. | Servidor de autorización MCP |
| Token de acceso de credenciales de cliente | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | El propio servicio | Servidor MCP B |
| Token de ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, al iniciar sesión en el agente | El agente |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, a través de `notes-agent` | Servidor de autorización MCP |
| Token de acceso de EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, a través de `notes-agent` | Servidor MCP A |

Un token para el servidor B se rechaza en el servidor A; también se rechazan un token que incluya ambos
servidores en su audiencia, un token del inquilino 2, un token que indique el emisor raíz
`https://auth.example.com` y un token caducado. Cada uno recibe
`401 invalid_token`.

## Identidad de servicio frente a delegación de usuario

Ambas extensiones omiten el navegador, por lo que es fácil confundirlas. La diferencia está en
a quién representa el token. Aquí, `notes-indexer` usa credenciales de cliente y
`notes-agent` usa EMA con el mismo servidor de notas.

| Pregunta | Credenciales de cliente (identidad de servicio) | Autorización administrada por la empresa (delegación de usuario) |
| --- | --- | --- |
| Extensión | `io.modelcontextprotocol/oauth-client-credentials` (Estable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Estable) |
| Quién lo inicia | Una tarea programada, sin ningún usuario presente | Alice, a través de un agente de IA en el que ha iniciado sesión |
| Quién avala al solicitante | El propio cliente, con un secreto o una aserción firmada | El IdP empresarial, con un ID-JAG sobre Alice |
| Concesión en el servidor de autorización MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Redirección del navegador | Ninguna | Ninguna. El agente nunca visita el punto de conexión de autorización del servidor de autorización MCP. |
| `sub` del token de acceso | `notes-indexer`, el cliente | `00u-alice`, la usuaria |
| `client_id` del token de acceso | `notes-indexer` | `notes-agent` |
| `aud` del token de acceso | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Quién limita los ámbitos | Lo que el servidor de autorización permite a ese cliente (`notes:read`) | La política del IdP para el grupo de la usuaria y, luego, el servidor de autorización |
| `list_my_notes` (actúa en nombre de un usuario) | 403 `user_delegation_required` | 200, actuando en nombre de `00u-alice` |
| `index_stats` (herramienta de servicio) | 200, sin usuario: el servicio actúa como tal | 200, actuando en nombre de `00u-alice` |
| Token de actualización | Ninguno. Solicita un token nuevo con las mismas credenciales. | Ninguno. Obtén un ID-JAG nuevo del IdP. |

Un token de credenciales de cliente tiene `sub` igual a `client_id`. El servidor de notas
lo trata como «sin usuario» y rechaza las herramientas que actúan en nombre de uno. Esa es una política
del servidor en este laboratorio, no una regla de la extensión. Tu servidor decide qué
herramientas puede invocar un servicio. Nunca permitas que un ID de cliente que coincida
con el sujeto de un usuario actúe como ese usuario; el servidor de autorización de este laboratorio se niega a
registrar un cliente así.

La política funciona del mismo modo mediante EMA. Bob está en ventas, así que el IdP le da
solo `notes:read`. Cuando `create_note` solicita `notes:write`, el agente aumenta
el nivel de autorización, el IdP sigue indicando solo lectura y el agente se detiene con
`403 insufficient_scope` en lugar de volver a intentarlo.

## Negocia la extensión y recurre a una alternativa cuando no está disponible

Las extensiones son opcionales: «Las extensiones son opcionales y nunca están activas de forma predeterminada»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Cada parte declara lo que admite:

- El cliente incluye la extensión en el
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions` de cada solicitud. Las
  transcripciones la muestran en cada `tools/call`.
- Para EMA, el cliente comprueba en los metadatos del servidor de autorización MCP
  si aparece `urn:ietf:params:oauth:grant-profile:id-jag` en
  `authorization_grant_profiles_supported` (sección 6 de EMA), y en los metadatos del IdP
  si aparece `urn:ietf:params:oauth:token-type:id-jag` en
  `identity_chaining_requested_token_types_supported`.
- Para las credenciales de cliente, el servidor de autorización incluye `client_credentials`
  en `grant_types_supported`. Un servidor MCP también puede anunciar la extensión en
  sus capacidades `server/discover`, que la extensión considera opcionales, pero
  recomendadas.

Cuando una parte no admite una extensión, «la parte que sí la admite debe
recurrir al comportamiento del protocolo básico o rechazar la solicitud con un
error adecuado si la extensión es obligatoria»
([Degradación gradual](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
El laboratorio prueba ambos resultados:

| Situación | Qué hace el cliente | Acceso concedido |
| --- | --- | --- |
| El servidor de autorización no anuncia el perfil ID-JAG y el agente tiene una alternativa | Usa el flujo básico de código de autorización. Nunca llama al IdP. | El mismo `notes:read` que habría solicitado |
| Lo mismo, pero el agente requiere EMA | Genera `ExtensionUnavailable` antes de enviar cualquier solicitud de token | Ninguno |
| El servidor de autorización no admite `client_credentials` | Genera `ExtensionUnavailable`. No se envían credenciales. | Ninguno |
| El servidor MCP no anuncia la extensión de credenciales de cliente | Sigue funcionando: los metadatos del servidor de autorización son los que deciden | Solo `reports:read` |

Recurrir a una alternativa nunca significa pedir más. El cliente alternativo solicita los
alcances indicados por el servidor MCP, no nada que la extensión pudiera haber permitido. Consulta
[la transcripción 04](transcripts/04-extension-not-advertised.md).

## Encuentra los metadatos de un emisor con ruta

El emisor del tenant 1 tiene una ruta: `https://auth.example.com/tenant1`. Hay dos
formas de incluir un nombre `/.well-known/` en una URL como esa:

- **Inserción en la ruta** coloca el nombre conocido entre el host y la ruta.
- **Anexado a la ruta** añade el nombre conocido después de la ruta.

Para las URL de emisor con componentes de ruta, «los clientes **DEBEN** probar los endpoints en el
siguiente orden de prioridad»
([Descubrimiento del servidor de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadatos del servidor de autorización OAuth 2.0 con inserción en la ruta:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Descubrimiento de OpenID Connect con inserción en la ruta:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Descubrimiento de OpenID Connect con anexado a la ruta:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Para un emisor sin ruta, como el IdP, el cliente prueba
`/.well-known/oauth-authorization-server` y luego
`/.well-known/openid-configuration` en la raíz.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

El entorno de prueba puede servir los metadatos del tenant 1 en cualquiera de las tres URL. También
sirve un señuelo en la raíz del host que indica el emisor `https://auth.example.com`
y ofrece un alcance `notes:admin`. El cliente se detiene en la primera respuesta `200`, nunca
solicita la URL raíz y rechaza cualquier documento cuyo `issuer` no coincida exactamente
con el emisor que buscó. La especificación dice que, si los emisores difieren,
«el cliente **NO DEBE** usar los metadatos». El SDK Python de MCP construye la misma
lista, y una prueba compara ambas. Consulta
[la transcripción 05](transcripts/05-pathful-issuer-discovery.md), donde las dos primeras
URL devuelven `404`.

## No cuentes con un token de actualización

Las [reglas para los tokens de actualización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) dan permiso a los clientes, no una garantía. Un cliente «**PUEDE** añadir
`offline_access` al parámetro `scope`» cuando el servidor de autorización lo incluye
en `scopes_supported`, y «**NO DEBE** suponer que se emitirán tokens de actualización;
la AS conserva la facultad de decidir». Los servidores MCP «**NO DEBERÍAN**» incluir
`offline_access` en sus metadatos de recursos protegidos.

El tenant 1 incluye `offline_access` y la concesión `refresh_token`, pero en este
escenario decide no emitir uno. Concede `notes:read` y omite
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

El cliente no vuelve a intentarlo con alcances adicionales ni envía una solicitud de actualización
para la que no tiene token. Cuando caduca el token de acceso, vuelve a autorizarse
exactamente con los alcances que solicitó la primera vez. Consulta
[la transcripción 06](transcripts/06-refresh-token-declined.md).

En todo el laboratorio se aplican dos reglas relacionadas:

- Una actualización nunca amplía el alcance. Una solicitud de actualización que pida más de lo
  concedido originalmente obtiene `invalid_scope`
  ([sección 6 de RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  un token de actualización no puede cambiar a otro recurso y cada token de actualización
  rotado funciona una sola vez. Para obtener más alcance, siempre hay que volver a solicitarlo al usuario.
- Los tokens de acceso EMA no incluyen un token de actualización. El servidor de autorización
  «NO DEBERÍA devolver un token de actualización» para un ID-JAG, y el cliente obtiene un ID-JAG nuevo
  cuando caduca el token de acceso
  ([sección 4.4.3 de ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Comprueba tres emisores distintos

«Emisor» aparece en tres comprobaciones distintas, y cada una detiene un ataque
diferente:

| Comprobación | Comparar | Con | Regla | Si no coincide |
| --- | --- | --- | --- | --- |
| Emisor de los metadatos | `issuer` en el documento de metadatos | El emisor a partir del cual construiste la URL | [sección 3.3 de RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | No uses los metadatos |
| Emisor de la respuesta de autorización | `iss` en la redirección de vuelta a tu aplicación | El emisor al que enviaste al usuario | [sección 2.4 de RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | No canjees el código ni muestres el error |
| Emisor del token de acceso | La reclamación `iss` del token | El servidor de autorización propio del servidor MCP | [sección 4 de RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

La segunda comprobación detiene un ataque de confusión, en el que un servidor de autorización malicioso
engaña a tu aplicación para que le envíe el código de otro servidor. Los clientes MCP «**DEBEN**
aplicar la validación de la sección 2.4 de RFC9207 antes de transmitir el
código de autorización a cualquier endpoint de token», y comparan mediante una comparación de cadenas simple,
sin ignorar mayúsculas y minúsculas ni normalizar barras finales
([Validación de la respuesta de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` en la respuesta | Acción del cliente |
| --- | --- | --- |
| `true` | Presente | Comparar con el emisor registrado |
| `true` | Ausente | Rechazar la respuesta |
| `false` o ausente | Presente | Comparar con el emisor registrado |
| `false` o ausente | Ausente | Continuar |

Las pruebas del laboratorio ejecutan cada fila de esa tabla con el
`validate_authorization_response_iss` del SDK Python de MCP, y comprueban que una discrepancia detenga el
cliente antes de cualquier solicitud de token. El ejemplo de TypeScript en
[Seguridad de MCP](../../02-Security/samples/cimd-dcr-auth/README.md) contiene las mismas
comprobaciones en
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«una discrepancia del emisor debe detener el proceso antes del intercambio del token».

> [!WARNING]
> El sujeto de un token no te dice quién lo emitió. El ID-JAG y el token de acceso
> se refieren ambos a `00u-alice`. Comprueba siempre `iss`, `aud` y `typ`
> en conjunto, y confía solo en los emisores que configuraste.

## Registra una vez por servidor de autorización

Los clientes que admiten todas las opciones «**DEBERÍAN**» registrarse en este orden
([Registro de clientes](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Información del cliente prerregistrado para ese servidor de autorización.
2. Un documento de metadatos de ID de cliente (CIMD), cuando el servidor de autorización establece
   `client_id_metadata_document_supported`.
3. Registro dinámico de clientes (DCR), que está obsoleto y se mantiene por
   compatibilidad con versiones anteriores.
4. Preguntar al usuario.

Las credenciales pertenecen al servidor de autorización que las emitió. Los clientes
«**DEBEN** asociar esas credenciales con el servidor de autorización específico
que las emitió, usando como clave el identificador `issuer` del servidor de autorización», y
«**NO DEBEN** reutilizar credenciales de cliente de otro servidor de autorización»
(la misma página, Vinculación al servidor de autorización).

En [la transcripción 07](transcripts/07-client-registration.md), el servidor de notas
cambia del tenant 1 al tenant 2. Tres clientes de escritorio tienen `notes-desktop`,
emitido por el tenant 1, así que ninguno lo envía al tenant 2:

- El cliente CIMD usa su ID de cliente HTTPS, que funciona en cualquier servidor de autorización
  compatible con CIMD. Nunca llama al endpoint de registro.
- Se rechaza un cliente DCR que omita `application_type`, porque OIDC
  lo trata como `web` y una aplicación `web` no puede usar un URI de redirección de bucle local. Los clientes DCR
  «**DEBEN** especificar un `application_type` adecuado».
- Un cliente DCR que envía `application_type: "native"` tiene éxito y almacena el
  nuevo ID de cliente bajo el emisor del tenant 2.

DCR tampoco puede crear una identidad de servicio. El servidor de autorización de este
laboratorio registra solo clientes públicos con las concesiones `authorization_code` y
`refresh_token`, y un documento CIMD no puede asignarse
`client_credentials`.

## Envía metadatos de solicitud que el servidor pueda comprobar

Cada solicitud MCP de las transcripciones incluye los encabezados `Mcp-Method` y `Mcp-Name`
junto con el cuerpo JSON-RPC
([HTTP transmitible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
El servidor MCP del entorno de prueba comprueba el token y luego rechaza una solicitud cuyos encabezados
no coincidan con el cuerpo, con HTTP `400` y el error JSON-RPC `-32020`, antes de
ejecutar cualquier herramienta. El
cliente también envía su versión del protocolo y la información del cliente en `_meta` en cada
solicitud, porque ninguna sesión los recuerda.

## Ejecuta el laboratorio

Sigue la [solución en Python](solution/python/README.md) para configurar todo y luego ejecuta la
demostración desde `solution/python`:

```powershell
python -W error demo.py
```

La demostración ejecuta ocho escenarios e imprime un informe JSON. Las transcripciones HTTP
incluidas muestran las mismas solicitudes en la red:

| Transcripción | Qué buscar |
| --- | --- |
| [01 Delegación de usuario](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` en la redirección, aumento del nivel de autorización a `notes:read notes:write` |
| [02 Credenciales de cliente](transcripts/02-client-credentials.md) | Aserción de cliente, `sub` igual a `client_id`, `403 user_delegation_required` |
| [03 Autorización gestionada por la empresa](transcripts/03-enterprise-managed-authorization.md) | Intercambio de tokens `audience`, concesión JWT bearer, ID-JAG rechazado por el servidor MCP |
| [04 Extensión no anunciada](transcripts/04-extension-not-advertised.md) | Sin solicitud al IdP, alternativa al flujo de código de autorización |
| [05 Descubrimiento de emisor con ruta](transcripts/05-pathful-issuer-discovery.md) | Dos respuestas `404`, luego metadatos en la tercera URL |
| [06 Token de actualización rechazado](transcripts/06-refresh-token-declined.md) | `offline_access` solicitado, `notes:read` concedido, nueva autorización |
| [07 Registro del cliente](transcripts/07-client-registration.md) | CIMD, una solicitud DCR rechazada y luego `application_type` `native` |

### Resultado esperado

El informe se resume aquí: se omiten algunas claves y todos los valores que se muestran
coinciden exactamente con la demostración. Una prueba compara este bloque con `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Verificar el comportamiento

Desde `solution/python`, ejecuta:

```powershell
python -W error -m pytest -q
```

Se esperan 33 pruebas aprobadas. Cada prueba termina con una auditoría que lee el registro
de solicitudes, verifica cada token emitido o aceptado y lo compara con
los límites tomados de la configuración: los ámbitos que define cada servidor MCP, la
asignación de cada servicio y la política de IdP de cada grupo. También se comprueba una renovación
con respecto a la concesión de la que procede. Así, ninguna prueba puede aprobarse mientras algún flujo amplíe
el acceso silenciosamente, y una metaprueba demuestra que la auditoría detecta cada tipo de ampliación.

| Criterio | Prueba |
| --- | --- |
| Los emisores y las audiencias del diagrama de intercambio ID-JAG coinciden con los tokens reales | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Los emisores y las audiencias del diagrama del contrato de credenciales de cliente coinciden con los tokens reales | `test_c1_client_credentials_contract_issuers_and_audiences` |
| La tabla de identidad del servicio frente a delegación de usuario coincide con los datos de prueba | `test_c2_service_identity_versus_user_delegation_table` |
| Solo metadatos locales, con sockets desactivados | `test_c3_all_metadata_comes_from_local_fixtures` |
| Emisor con ruta: inserción y luego anexado, en el orden SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| El servidor de autorización rechaza un token de actualización y el cliente vuelve a autorizarse con los mismos ámbitos | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegación de usuario con PKCE y `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tres audiencias distintas, y el servidor MCP nunca acepta un ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Se rechaza un token con una audiencia incorrecta | `test_wrong_audience_token_rejected` |
| Alternativa cuando EMA no se anuncia | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Credenciales de cliente no compatibles | `test_client_credentials_not_supported_fails_cleanly` |
| Se rechaza una discrepancia de `iss` de RFC 9207 antes de la solicitud del token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Las tres comprobaciones del emisor son distintas | `test_three_issuer_checks_are_distinct` |
| Una renovación nunca amplía los ámbitos | `test_refresh_never_broadens_scope` |
| EMA renueva con un ID-JAG nuevo, no con un token de actualización | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| El servidor de autorización rechaza los ID-JAG incorrectos: `aud`, `resource`, `client_id`, `typ` o clave de firma incorrectos, caducados, sin sujeto o con un ámbito que excede el del ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| El IdP aplica la política de grupo y las reglas de audiencia durante el intercambio de tokens | `test_idp_enforces_policy_on_token_exchange` |
| Las credenciales de cliente se mantienen dentro de la asignación de cada servicio | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Ambos puntos de conexión de tokens rechazan varios métodos de autenticación de cliente con HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` y `Mcp-Name` deben coincidir con el cuerpo | `test_mcp_request_headers_must_match_body` |
| Credenciales identificadas por emisor | `test_credentials_keyed_by_issuer_after_server_moves` |
| Orden de registro, CIMD y DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Los proveedores del SDK de Python de MCP funcionan con los datos de prueba | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| La auditoría detecta las ampliaciones | `test_audit_detects_each_kind_of_broadening` |
| Las transcripciones y este README coinciden con los datos de prueba | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

El [port a TypeScript](solution/typescript/README.md) ejecuta pruebas con la
misma auditoría. Desde `solution/typescript`, ejecuta `npm ci`, `npm run build` y
`npm test`. Cubren las tres audiencias, el rechazo de la audiencia incorrecta, la
alternativa y su fallo limpio, la discrepancia de `iss` de RFC 9207, el token de
actualización rechazado, el descubrimiento con rutas y las credenciales identificadas por emisor.

## Pruébalo con un inquilino real

Para repetir el laboratorio con un proveedor de identidad real, primero comprueba sus
metadatos publicados. Busca `authorization_grant_profiles_supported` en el servidor de
autorización MCP y `identity_chaining_requested_token_types_supported`
en el IdP. Si falta alguno, el proveedor no admite EMA y tu
cliente debería usar la alternativa, como en la transcripción 04. Después compara los tokens decodificados
con la tabla de [Todos los tokens del laboratorio](#every-token-in-the-lab).

> [!NOTE]
> Este laboratorio no se ha ejecutado con Microsoft Entra ID, Okta ni ningún otro
> IdP alojado. Aquí, si un proveedor determinado emite ID-JAG y con qué notificaciones, está
> **SIN VERIFICAR**. La [lección sobre Entra ID](../mcp-security-entra/README.md)
> muestra una configuración funcional de delegación de usuario con un inquilino real.

## Qué no verifica este laboratorio

Estos aspectos quedan fuera de lo ejecutado por las pruebas y cada uno está marcado como **SIN VERIFICAR**:

- El comportamiento de los proveedores de identidad reales, incluidos Microsoft Entra ID y Okta.
- Redes reales y TLS. Todas las solicitudes son llamadas a funciones dentro del proceso.
- Partes del laboratorio de Python que el port a TypeScript no repite, como
  las pruebas de proveedores del SDK y el registro CIMD y DCR. Su README las enumera.
- La validación de Markdown y la representación de Mermaid en este README.
- La conformidad completa del servidor MCP. El servidor de prueba solo responde a `tools/call`.
  Su objeto de capacidades es el que llevaría un resultado `server/discover`,
  pero no ofrece el método `server/discover`.
- Aserciones SAML o tokens de actualización del IdP como sujeto del intercambio de tokens.
- La gestión de claves en producción. Los datos de prueba generan claves desechables al iniciar.

## Relación con otras lecciones

- [Seguridad de MCP](../../02-Security/README.md) presenta OAuth para MCP e incluye
  el ejemplo de CIMD y DCR en TypeScript.
- [Entra ID](../mcp-security-entra/README.md) emite tokens de acceso genéricos de Entra
  para la delegación de usuario. No muestra el intercambio ID-JAG.
- [Demostración de OAuth 2.0](../mcp-oauth2-demo/README.md) ejecuta un servidor de autorización
  de Spring con `client_credentials`. Es anterior al contrato de la extensión de credenciales de cliente,
  por ejemplo, la audiencia de la aserción de cliente.

## Procedencia de las fuentes

Verificado el 2026-12-03 con respecto a las páginas publicadas que se indican a continuación. Ambas extensiones
de autorización aparecen como **Estables** en la
[descripción general de extensiones](https://modelcontextprotocol.io/extensions/overview).

### Fuentes normativas

| Tema | Fuente | Estado |
| --- | --- | --- |
| EMA: intercambio de tokens `audience` y `resource` (OBLIGATORIO), audiencia del token de acceso (OBLIGATORIO), descubrimiento mediante `authorization_grant_profiles_supported` | [Descripción general de EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Especificación de EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) secciones 4, 5.1, 6 | SEP-990, Estable |
| Formato ID-JAG, `typ` `oauth-id-jag+jwt`, sin token de actualización (NO DEBERÍA), metadatos del IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) secciones 4.4.1, 4.4.3, 7 | Borrador de Internet del IETF |
| Credenciales de cliente: aserción `iss`, `sub` y `aud` (solo emisor), capacidad de cliente en `_meta`, anuncio opcional del servidor | [Credenciales de cliente de OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [especificación 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Estable |
| Las extensiones son optativas; usar una alternativa o rechazar si no son compatibles | [Descripción general de extensiones](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Actual |
| Orden de descubrimiento de emisores con rutas (OBLIGATORIO), emisor exacto en los metadatos (OBLIGATORIO) | [Descubrimiento del servidor de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (PUEDE), no se debe dar por supuesto un token de actualización (PROHIBIDO), no en los metadatos del recurso (NO DEBERÍA) | [Tokens de actualización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| La solicitud de elevación de privilegios pide la unión de los ámbitos | [Flujo de autorización de elevación de privilegios](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validación de `iss` en la respuesta de autorización (OBLIGATORIO), sin normalización (PROHIBIDO) | [Validación de la respuesta de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Orden de registro (DEBERÍA), `application_type` (OBLIGATORIO), credenciales identificadas por emisor (OBLIGATORIO) | [Registro de cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR obsoleto |
| La renovación no puede ampliar los ámbitos | [RFC 6749 sección 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Las URL de metadatos y el emisor deben coincidir | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) secciones 3.1 y 3.3 | RFC |
| Comprobaciones de `typ` `at+jwt` y `iss` y `aud` del token de acceso | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) sección 4 | RFC |
| Intercambio de tokens, concesión JWT bearer y aserciones de cliente, PKCE, indicadores de recurso, metadatos de recursos protegidos | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Prácticas del laboratorio, no de la especificación

- El error `user_delegation_required` y la regla de que los tokens de servicio no pueden
  invocar herramientas de usuario son políticas del servidor de este laboratorio.
- La política de grupos del IdP, las asignaciones de ámbitos por servicio y la decisión del servidor de autorización
  de descartar `offline_access` son ajustes de los datos de prueba.
- Volver a autorizar con los mismos ámbitos tras el rechazo de un token de actualización es una práctica segura
  que se deriva de lo indicado anteriormente como PROHIBIDO. La especificación no
  prescribe qué hace el cliente después.
- Rechazar un ID de cliente que coincida con un sujeto de usuario, rechazar aserciones
  reproducidas y limitar la duración de las aserciones a 300 segundos son decisiones
  de refuerzo de seguridad.
- `X-Fixture-User` representa una sesión del navegador. Los servidores de autorización reales
  utilizan cookies y una página de inicio de sesión.

Volver a [Temas avanzados](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->