# Política de la pasarela: autoriza la solicitud que la pasarela realmente reenvía

> Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Muchas implementaciones de MCP colocan una pasarela delante del servidor. La pasarela enruta,
limita la velocidad y autoriza el tráfico, a menudo sin analizar JSON. Desde
2026-07-28, los clientes HTTP copian el método JSON-RPC, el nombre de la herramienta o el recurso,
y los argumentos seleccionados de la herramienta en encabezados HTTP para que las pasarelas puedan hacerlo
de forma eficiente. Esos encabezados son afirmaciones del cliente, no hechos. En este laboratorio,
crearás una pasarela que demuestra que los encabezados coinciden con el cuerpo, autentica el
token y luego autoriza a partir del token y del cuerpo que reenvía, nunca basándose solo en
un encabezado.

Piensa en la recepción de un edificio de oficinas. Tu pegatina de visitante dice «Piso 3,
reunión con Sam». El guardia comprueba que la pegatina coincida con la reserva en
el registro de visitantes, verifica tu documento de identidad y decide basándose en la reserva y el documento
de identidad. Si la pegatina no coincide con la reserva, te envían de vuelta a recepción,
y una pegatina por sí sola nunca abre una puerta.

## Objetivos de aprendizaje

- Comprueba `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, y `Mcp-Param-*`
  que coincidan con el cuerpo JSON-RPC, y rechaza cualquier discrepancia con HTTP 400 y `-32020`.
- Anota un argumento de herramienta no secreto con `x-mcp-header`, y reconoce las
  anotaciones que la especificación prohíbe.
- Mantén la autenticación (firma, emisor, audiencia, caducidad) separada de la
  autorización (ámbitos), y demuestra que los encabezados proyectados nunca conceden acceso.
- Devuelve un `403 insufficient_scope` desafío y luego realiza una elevación acotada que
  solicite la unión de los ámbitos y gestione a un usuario que se niega.
- Propaga el contexto de seguimiento `traceparent`, `tracestate`, y `baggage` a través del salto MCP hasta un
  proveedor posterior, y elimina la información sensible por el camino.
- Reintenta una escritura cuya respuesta se perdió con un nuevo ID de solicitud y la misma
  clave de operación, para que la escritura se realice una sola vez.

## Requisitos previos

Completa [Saludo MCP protegido con OAuth](../mcp-oauth2-demo/README.md),
[Enruta solicitudes de herramientas MCP](../mcp-routing/README.md), y
[Solicitudes sin estado y manejadores explícitos](../../03-GettingStarted/17-stateless-core/README.md).
El [ejemplo de autorización CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
presenta las comprobaciones de encabezados y RFC 9207 en las que se basa este laboratorio.

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` y `@modelcontextprotocol/client` 2.4.0 | [Solución en TypeScript](solution/typescript/README.md) |

No necesitas una suscripción a la nube, un proveedor de identidad real ni credenciales de
producción. Todo se ejecuta en `127.0.0.1` con un emisor local cuya clave de firma
es pública intencionadamente, así que nunca la reutilices. La política de Azure API Management
al final de esta lección es una actividad opcional y no probada.

## Flujo de la solicitud

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Cada solución tiene las mismas cuatro partes:

| Parte | Python | TypeScript | Qué hace |
| --- | --- | --- | --- |
| Pasarela | `gateway.py` | `src/gateway.ts` | Valida, autentica, autoriza, registra un tramo y reenvía exactamente los bytes que comprobó. |
| Servidor MCP | `server.py` | `src/server.ts` | Expone `get_forecast(region)` y `book_slot(operation_key, region, slot)`, vuelve a comprobar los ámbitos y llama al proveedor. |
| Cliente host | `client.py` | `src/client.ts` | Replica los encabezados, eleva los ámbitos, propaga el contexto de seguimiento y reintenta de forma segura las respuestas perdidas. |
| Emisor del laboratorio | `tokens.py` | `src/tokens.ts` | Emite y verifica tokens HS256, y ejecuta una simulación de consentimiento e intercambio de códigos. |

## Ejecuta el laboratorio

Desde [`solution/python`](solution/python/README.md), instala el SDK fijado y
ejecuta el cliente host. Inicia el proveedor, el servidor MCP y la pasarela
en puertos loopback libres.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Salida esperada:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Salida | Qué muestra |
| --- | --- |
| `tools/list` | Ninguna de las dos herramientas está excluida, así que ambas `x-mcp-header` anotaciones son válidas. |
| `same_trace` | El tramo del servidor comparte el ID de seguimiento del host. |
| `provider hop` | El host envió `tenant=contoso,user.email=alice@example.com`. Solo el miembro `tenant` incluido en la lista de permitidos llegó al proveedor. |
| `step-up consent` | El token tenía `forecast:read`. El `book_slot` desafío solicitó `slots:book`, y el cliente pidió la unión de ambos. |
| `book_slot` | La pasarela descartó la primera respuesta después de confirmar la reserva. El reintento usó un nuevo ID de solicitud y la misma clave de operación, así que el almacén reprodujo la reserva en lugar de crear una segunda. |

La solución en TypeScript solo tiene pruebas. Desde
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Comprueba los encabezados de enrutamiento con el cuerpo

Un cliente HTTP con transporte Streamable envía estos encabezados en cada POST. Una pasarela puede
leerlos sin analizar JSON, así que primero debe demostrar que son correctos.

| Encabezado | Origen en el cuerpo | Obligatorio en |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Cada solicitud |
| `Mcp-Method` | `method` | Cada solicitud |
| `Mcp-Name` | `params.name` | `tools/call` y `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Un método que no especifica nada, como `tools/list` o `server/discover`, no tiene
`Mcp-Name`, y la pasarela lo acepta:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Parte de una solicitud válida, cambia una cosa y la pasarela la rechaza
antes de reenviar nada. Estos son los mismos casos negativos que el
[ejemplo de seguridad 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
envía a su servidor:

| Cambio en una solicitud válida | Resultado | Prueba de Python |
| --- | --- | --- |
| Elimina `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Envía `Mcp-Method: tools/list` con un `tools/call` cuerpo | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Envía `tools/call` sin `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Envía `resources/read` con `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Elimina `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Envía `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` con `data.supported` | `test_older_protocol_version_rejected_400_32022` |

La solicitud válida `tools/list` anterior, sin `Mcp-Name`, es
`test_tools_list_without_mcp_name_passes`.

Para `resources/read`, `Mcp-Name` lleva el URI, por ejemplo
`Mcp-Name: forecast://regions`. Un valor que no se pueda transmitir como ASCII simple usa el marcador
de `=?base64?...?=` , y la pasarela lo decodifica antes de compararlo.

La pasarela ejecuta sus comprobaciones en un orden fijo, y cada error detiene la
solicitud antes de que se reenvíe nada:

1. Rechaza una solicitud de navegador `Origin` (403), un cuerpo que no sea JSON (415), o un cuerpo de más de
   64 KB (413).
2. Autentica el token bearer (401).
3. Analiza una solicitud JSON-RPC (`-32700` o `-32600`).
4. Rechaza un encabezado de enrutamiento repetido, la ausencia de `MCP-Protocol-Version`
   (`-32020`), o una versión que la pasarela no admite (`-32022`).
5. Comprueba `Mcp-Method` y `Mcp-Name` con el cuerpo (`-32020`).
6. Busca la herramienta o el método en la política de la pasarela. Si no está en la lista, se rechaza.
   403 `access_denied`.
7. Comprueba cada encabezado `Mcp-Param-*` con los argumentos de la herramienta (`-32020`).
8. Comprueba los ámbitos (403 `insufficient_scope`).
9. Registra un tramo de la pasarela y reenvía los bytes validados.

Si un encabezado no coincide con el cuerpo, se devuelve HTTP 400 y un error JSON-RPC,
por ejemplo:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Replica un argumento no secreto con `Mcp-Param-Region`

Un servidor puede pedir a los clientes que copien un argumento de herramienta en un `Mcp-Param-{Name}`
encabezado. La región del pronóstico no es secreta, así que el servidor de Python la anota:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` y luego devuelve este esquema de propiedad, y el cliente envía
`Mcp-Param-Region: north` en cada llamada:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

La especificación considera inválida una anotación si su valor está vacío, no es
un token RFC 9110 o repite otra anotación sin distinguir entre mayúsculas y minúsculas. También es
inválida en un `number`, `object`, o `array` parámetro, o en una propiedad
a la que se llega mediante `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
o `$ref`. Los clientes deben excluir de su lista de herramientas cualquier herramienta con una anotación inválida.
El SDK de Python va más allá y se niega a registrar la herramienta.

> [!IMPORTANT]
> Los proxies, equilibradores de carga y registros pueden ver los valores de los encabezados. Nunca anotes una
> contraseña, clave de API, token ni dato personal. La especificación dice que los servidores
> **NO DEBERÍAN** hacerlo.

La pasarela también reenvía un encabezado `Mcp-Param-*` que no reconoce, tal como exige la
especificación, pero ese encabezado nunca cambia una decisión de política.

## Autentica y luego autoriza a partir del cuerpo

La pasarela ejecuta dos comprobaciones independientes, y una prueba cubre cada error por
separado.

**La autenticación** responde a «¿Quién está llamando?». La pasarela verifica la
firma, `iss`, `aud`, y `exp`. Un token de otro emisor falla incluso
si contiene todos los ámbitos, y un token emitido para otro recurso falla
porque la audiencia debe ser la URL de esta pasarela. Ambos generan un error 401 `invalid_token`.
Una solicitud sin token genera un error 401 sin código de error, además de `scope` y
`resource_metadata` para que el cliente sepa por dónde empezar:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**La autorización** responde a «¿Puede esta persona que llama hacer lo que pide el cuerpo?». La pasarela
lee el nombre de la herramienta del cuerpo (después de confirmar que los encabezados coinciden con él) y
busca el ámbito requerido. `slots:admin` implica `slots:book`, porque
los servidores deben tener en cuenta las jerarquías de ámbitos. Si falta un ámbito, se devuelve un único
desafío que enumera todos los ámbitos que requiere la operación:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Los encabezados proyectados nunca autorizan. Una solicitud cuyos encabezados indican
`get_forecast` mientras que el cuerpo llama a `book_slot` falla en la comprobación de encabezados antes de que se ejecute
cualquier lógica de ámbitos. La identidad de quien llama proviene únicamente de la `sub`
declaración del token. La pasarela ignora `clientInfo` y reenvía solo una lista permitida de
encabezados, por lo que un encabezado como `X-User: admin` nunca llega al servidor.

El servidor MCP vuelve a validar el mismo token y a comprobar los ámbitos, así que una solicitud
que omita la pasarela tampoco puede hacer más de lo que permite su token. Cuando el
servidor llama al proveedor, usa sus propias credenciales, nunca el token del usuario.

## Solicita una elevación cuando falta un ámbito

Cuando el host recibe `403 insufficient_scope`, hace lo siguiente:

1. Lee `scope` del desafío.
2. Solicita la unión de los ámbitos que pidió antes y de los
   ámbitos del desafío. En Python, `union_scopes()` de `mcp.client.auth.utils` se encarga de esto.
3. Ejecuta el consentimiento. El emisor del laboratorio llama a una función de devolución de llamada de consentimiento que una prueba puede configurar
   para aprobar, rechazar o conceder solo algunos ámbitos.
4. Valida `iss` en la respuesta de autorización frente al emisor registrado
   antes de canjear el código (RFC 9207).
5. Reintenta la solicitud original una vez con el nuevo token y un nuevo ID de solicitud.

El cliente permite un paso adicional de autorización por servidor y operación. Si el usuario
lo rechaza, el cliente genera `StepUpDeclined`, conserva su token actual y
no vuelve a solicitarlo para esa operación. Las llamadas que ya permitía el token
anterior siguen funcionando. Si el emisor concede solo algunos de los ámbitos, el reintento
vuelve a fallar y el cliente se detiene en lugar de entrar en un bucle.

> [!NOTE]
> El emisor del laboratorio no tiene redirección del navegador, PKCE, detección automática ni
> registro de cliente. Solo muestra la lógica de consentimiento, unión, `iss` y reintento. Usa
> el [ejemplo de autorización CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> o un proveedor de identidad real para el flujo completo de código de autorización.

## Propagar un seguimiento a través del salto MCP

El host incluye el contexto de seguimiento W3C en `_meta` de la solicitud:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Cada salto inicia un tramo secundario con el mismo ID de seguimiento y un nuevo ID de tramo:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Los tramos de la pasarela y del servidor son hermanos porque la pasarela reenvía el
cuerpo sin cambios, por lo que `_meta.traceparent` sigue nombrando el tramo del host. Para que la
pasarela sea el tramo principal del servidor, tendría que reescribir el cuerpo que acaba de
validar.

En el salto al proveedor, el servidor envía el seguimiento en encabezados HTTP estándar. Solo
reenvía `tracestate` cuando se ha analizado `traceparent`, y conserva únicamente
las claves de equipaje permitidas. Elimina las propiedades de miembros delimitadas por punto y coma
porque la lista de claves permitidas no autoriza esas propiedades. Esto descarta
`user.email` tanto como miembro separado como propiedad de `tenant`. Un
`traceparent` malformado no hace que falle la llamada. El servidor inicia un nuevo seguimiento y descarta
`tracestate`, tal como exige W3C Trace Context.

## Reintentar una respuesta perdida sin repetir el efecto secundario

El 2026-07-28, un flujo de respuesta interrumpido pierde la solicitud en curso. No hay
repetición de `Last-Event-ID`. El cliente debe volver a enviar la solicitud con un nuevo
ID de solicitud, por lo que tu aplicación debe hacer que el reintento sea seguro.

La pasarela de prueba reenvía una llamada `book_slot`, permite que se confirme la reserva y
luego devuelve un flujo de eventos vacío. El cliente no recibe respuesta y genera
`ResponseLost`. Entonces envía los mismos argumentos, incluido el mismo
`operation_key`, con un nuevo ID JSON-RPC. El almacén de reservas se indexa por quien llama
y la clave de operación, por lo que devuelve la primera reserva con `replayed: true`
en lugar de reservar de nuevo. Una prueba correspondiente muestra que una clave nueva reservaría
dos veces, y otra muestra que reutilizar una clave con argumentos distintos provoca un error.

> [!TIP]
> Genera la clave de operación una sola vez por cada intención del usuario, antes del primer
> intento, y reutilízala en cada reintento de esa intención.

## Requisitos normativos y prácticas del laboratorio

| Regla | Nivel | Fuente | Evidencia del laboratorio |
| --- | --- | --- | --- |
| Enviar `Mcp-Method` en cada solicitud y `Mcp-Name` en `tools/call`, `resources/read` y `prompts/get` | OBLIGATORIO | [Encabezados de solicitud estándar](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Pruebas de enrutamiento |
| Rechazar un encabezado de enrutamiento ausente o que no coincida con 400 y `-32020` | DEBE | [Validación del servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Pruebas de enrutamiento |
| Un intermediario que depende de encabezados reflejados rechaza una versión ausente o antigua | DEBERÍA | [Validación del servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Pruebas de versión |
| Los servidores pueden anotar parámetros; los clientes los reflejan y descartan las herramientas con anotaciones no válidas | PUEDE / DEBE | [Encabezados personalizados de parámetros de herramientas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | Pruebas de `Mcp-Param` |
| No anotar parámetros sensibles | NO DEBERÍA | [Herramientas: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` es el único valor anotado |
| Validar los valores de encabezado frente al cuerpo; reenviar los encabezados `Mcp-Param-*` no reconocidos | DEBE | [Comportamiento del servidor para encabezados personalizados](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | Pruebas de `Mcp-Param` |
| Validar el encabezado `Origin` y rechazar uno no válido con 403 | DEBE | [Seguridad y punto de conexión](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Prueba de origen |
| Validar la audiencia del token; devolver 401 para un token no válido o caducado | DEBE | [Gestión de tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Pruebas de autenticación |
| No pasar el token del cliente a una API ascendente | NO DEBE | [Consideraciones de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Prueba de credenciales del proveedor |
| Devolver 403 con `insufficient_scope`, `scope` y `resource_metadata`, enumerando todos los ámbitos necesarios en un solo desafío | DEBERÍA | [Errores de ámbito insuficiente en tiempo de ejecución](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Pruebas de ámbitos |
| Tener en cuenta las jerarquías de ámbitos | DEBE | [Flujo de autorización con paso adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Prueba de `slots:admin` |
| Solicitar la unión de ámbitos, reintentar como máximo unas pocas veces y llevar un registro de los intentos | DEBERÍA | [Flujo de autorización con paso adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Pruebas del paso adicional |
| Validar un `iss` presente antes de canjear el código | DEBE | [Validación de la respuesta de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Pruebas de RFC 9207 |
| Si están presentes, `traceparent`, `tracestate` y `baggage` deben seguir los formatos W3C | DEBE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Pruebas de seguimiento |
| Volver a emitir una solicitud de un flujo interrumpido con un nuevo ID de solicitud | DEBE | [Elemento 9 del registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Pruebas de respuesta perdida |
| Denegar herramientas desconocidas, permitir solo los encabezados reenviados incluidos en la lista, filtrar el equipaje, usar una clave de operación | Práctica | Este laboratorio | Todos los grupos de pruebas |

## Asignar las comprobaciones a Azure API Management (opcional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) esboza las mismas comprobaciones como una directiva de Azure API
Management, siguiendo
[Configurar el límite de APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Usa `validate-jwt` para la autenticación, analiza el cuerpo con
`preserveContent: true`, compara `Mcp-Method`, `Mcp-Name` y
`Mcp-Param-Region` con el cuerpo, comprueba los ámbitos del token validado y
reenvía la solicitud con `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` es una opción electiva no probada. No se ha implementado ni ejecutado. Pruébala
> en una instancia de API Management que no sea de producción antes de confiar en ella. Las
> pruebas de Python y TypeScript definen el comportamiento de referencia.

## Diferencias entre los SDK que notarás

- **Anotaciones no válidas:** Python genera `InvalidSignature` al registrar
  la herramienta. TypeScript 2.4.0 registra una advertencia y la registra de todos modos, por lo que la
  prueba de TypeScript comprueba el analizador de anotaciones propio de la pasarela.
- **Comprobaciones de enrutamiento:** `classify_inbound_request()` de Python comprueba `Mcp-Name`.
  El SDK de TypeScript mantiene internamente sus comprobaciones de presencia y nombre, así que
  `src/gateway.ts` las realiza por su cuenta.
- **Desafío por token ausente:** Ambas pasarelas del laboratorio no envían ningún código de error cuando
  falta el token, tal como recomienda la sección 3.1 de RFC 6750. El propio
  `requireBearerAuth` del SDK de TypeScript añade `invalid_token`.
- **Topología:** Python ejecuta la pasarela, el servidor y el proveedor como tres
  procesos de escucha de bucle invertido. TypeScript ejecuta solo la pasarela en bucle invertido y llama al
  servidor y al proveedor en el mismo proceso.

## Verificar el comportamiento

Python tiene 44 pruebas en `test_gateway.py`, y TypeScript tiene 27 pruebas en
`test/gateway.test.ts`. No requieren conexión y usan puertos de bucle invertido efímeros.

| Criterio | Prueba de Python | Prueba de TypeScript |
| --- | --- | --- |
| Pasa una solicitud válida sin `Mcp-Name` | `test_tools_list_without_mcp_name_passes` | "tools/list sin Mcp-Name pasa" |
| `Mcp-Name` es el URI en `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | No portada |
| Si falta `Mcp-Method` o no coincide, se obtiene 400 y `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Si falta Mcp-Method, se rechaza con 400 y -32020", "Se rechaza Mcp-Method si no coincide con el cuerpo" |
| Si falta `Mcp-Name` o no coincide, se rechaza y no se reenvía | `test_missing_mcp_name_on_tools_call_rejected` | "Se rechaza y no se reenvía Mcp-Name si no coincide con el cuerpo", "Se rechaza y no se reenvía una llamada tools/call sin Mcp-Name" |
| Se comprueba la versión del protocolo | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "Si falta la versión del protocolo, se obtiene -32020; si es antigua, -32022" |
| Se rechazan los encabezados repetidos, `Origin` y GET | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "Se rechaza un encabezado de enrutamiento repetido" |
| Se refleja y valida una anotación `Mcp-Param-Region` válida | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "El esquema enumerado contiene x-mcp-header y el cliente del SDK lo refleja" |
| Se rechaza una anotación no válida | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "Anotaciones x-mcp-header válidas y no válidas" |
| Se rechaza una discrepancia entre el encabezado y el cuerpo o la falta del encabezado `Mcp-Param` | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "Se rechaza y no se reenvía un encabezado Region que no coincide con el cuerpo", "Se rechaza si falta el encabezado Region" |
| Se reenvía un encabezado `Mcp-Param` no reconocido y no concede nada | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | No portada |
| Autenticación: token, emisor, audiencia, vencimiento o firma ausentes | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "Un token ausente obtiene 401 con metadatos del recurso y sin código de error", "Un token del emisor equivocado obtiene 401 incluso con todos los ámbitos", "Un token para otro recurso obtiene 401", "Un token caducado obtiene 401" |
| Autorización: ámbitos, separados del emisor | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "Si falta un ámbito, se obtiene 403 insufficient_scope con el ámbito que se debe solicitar" |
| Los encabezados proyectados y `clientInfo` no autorizan | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "Los encabezados proyectados no autorizan: los encabezados indican una herramienta permitida, el cuerpo indica otra", "La identidad proviene del token, no de clientInfo ni de un encabezado" |
| El servidor vuelve a comprobar los ámbitos | `test_server_rechecks_scope_when_gateway_bypassed` | "El servidor vuelve a comprobar los ámbitos cuando se omite la pasarela" |
| Paso adicional: desafío, consentimiento, unión, un reintento | `test_step_up_challenge_consent_union_and_single_retry` | "Desafío, consentimiento, unión de ámbitos y un reintento" |
| Rechazar el paso adicional conserva el acceso existente y no crea un bucle | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "Rechazar conserva el acceso existente y no crea un bucle" |
| Los reintentos del paso adicional están limitados | `test_step_up_bounded_when_issuer_grants_subset` | "Los reintentos están limitados cuando el emisor concede solo un subconjunto" |
| Se comprueba `iss` de RFC 9207 antes del intercambio del código | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: un iss incorrecto o ausente detiene el proceso antes del intercambio del token" |
| Mismo ID de seguimiento y vínculos de parentesco correctos con el proveedor | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "Mismo ID de seguimiento, nuevos ID de tramo, tracestate conservado, equipaje sensible descartado" |
| `tracestate` conservado, equipaje sensible descartado, token del usuario no reenviado | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "Mismo ID de seguimiento, nuevos ID de tramo, tracestate conservado, equipaje sensible descartado" |
| Un `traceparent` malformado inicia un nuevo seguimiento | `test_malformed_traceparent_starts_new_trace_not_rejected` | "Un traceparent malformado inicia un nuevo seguimiento en lugar de hacer que falle la llamada" |
| Respuesta perdida: nuevo ID, misma clave, un efecto secundario, sin `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "Nuevo ID de solicitud, misma clave de operación, una reserva" |
| Una respuesta perdida sin reintentos disponibles genera `ResponseLost` | `test_fresh_key_retry_would_double_book` | "una respuesta perdida se muestra como ResponseLost cuando se agotan los reintentos" |
| Una clave nueva reserva dos veces y una clave reutilizada con argumentos nuevos falla | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | No implementado |
| El resultado de demostración documentado coincide | `test_documented_demo_output` | No aplicable |

## Lo que este laboratorio no cubre

- Un proveedor de identidad real, redirecciones del navegador, PKCE, descubrimiento
  del servidor de autorización, registro de clientes y tokens de actualización.
- Un SDK y un exportador de OpenTelemetry. El laboratorio registra los spans en memoria para que las pruebas
  puedan comprobarlos.
- Caché de respuestas en la puerta de enlace. Comprueba el `cacheScope` de cada resultado antes de que una
  caché intermediaria compartida lo almacene.
- La extensión Tasks, la limitación de velocidad y la gestión de claves en producción.

## Procedencia del código fuente

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers` y
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (rechaza un `x-mcp-header` no válido durante el registro) y
  `src/mcp/client/auth/utils.py` (`union_scopes` y
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) y
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Los patrones del laboratorio siguen `02-Security/samples/cimd-dcr-auth` en este
  repositorio, sin modificarlo.
- [Transporte HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  y el [registro de cambios del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Contexto de seguimiento W3C](https://www.w3.org/TR/trace-context/),
  [Equipaje W3C](https://www.w3.org/TR/baggage/) y
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Volver a las [lecciones de temas avanzados](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->