# Política de gateway: autorizar la solicitud que el gateway realmente reenvía

> Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Muchas implementaciones de MCP colocan un gateway delante del servidor. El gateway enruta,
limita la velocidad y autoriza el tráfico, a menudo sin analizar JSON. Desde
2026-07-28, los clientes HTTP copian el método JSON-RPC, el nombre de la herramienta o del recurso,
y algunos argumentos de la herramienta en encabezados HTTP para que los gateways puedan hacerlo
de forma económica. Esos encabezados son afirmaciones del cliente, no hechos. En este laboratorio,
crearás un gateway que demuestra que los encabezados coinciden con el cuerpo, autentica el
token y, luego, autoriza usando el token y el cuerpo que reenvía, nunca basándose solo en
un encabezado.

Piensa en la recepción de un edificio de oficinas. Tu credencial de visitante dice «Piso 3,
reunión con Sam». El guardia comprueba que la credencial coincida con la reserva en
el registro de visitantes, verifica tu documento de identidad y decide según la reserva y el documento
de identidad. Si la credencial no coincide con la reserva, te envían de vuelta a recepción,
y la credencial por sí sola nunca abre una puerta.

## Objetivos de aprendizaje

- Comprobar `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`y `Mcp-Param-*`
  contra el cuerpo JSON-RPC, y rechazar las discrepancias con HTTP 400 y `-32020`.
- Anotar un argumento de herramienta no secreto con `x-mcp-header`y reconocer las
  anotaciones que la especificación prohíbe.
- Mantener la autenticación (firma, emisor, audiencia, expiración) separada de la
  autorización (ámbitos)y demostrar que los encabezados proyectados nunca conceden acceso.
- Devolver un `403 insufficient_scope` desafío y, luego, realizar una solicitud de elevación acotada que
  solicite la unión de los ámbitos y gestione el rechazo del usuario.
- Propagar `traceparent`, `tracestate`de W3C `baggage` a través del salto MCP hasta un proveedor
  posterior y eliminar los datos sensibles innecesarios durante el proceso.
- Reintentar una escritura cuya respuesta se perdió con un nuevo ID de solicitud y la misma
  clave de operación, para que la escritura se realice una sola vez.

## Requisitos previos

Completa [Saludo de MCP protegido con OAuth](../mcp-oauth2-demo/README.md),
[Enrutamiento de solicitudes de herramientas MCP](../mcp-routing/README.md)y
[Solicitudes sin estado y manejadores explícitos](../../03-GettingStarted/17-stateless-core/README.md).
El ejemplo de autorización [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
presenta las comprobaciones de encabezados y RFC 9207 sobre las que se basa este laboratorio.

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` y `@modelcontextprotocol/client` 2.4.0 | [Solución en TypeScript](solution/typescript/README.md) |

No necesitas una suscripción a la nube, un proveedor de identidad real ni credenciales de
producción. Todo se ejecuta en `127.0.0.1` con un emisor local cuya clave de firma
es pública intencionalmente, así que nunca la reutilices. La política de Azure API Management
al final de esta lección es una opción electiva, opcional y no probada.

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
| Gateway | `gateway.py` | `src/gateway.ts` | Valida, autentica, autoriza, registra un tramo y reenvía exactamente los bytes que verificó. |
| Servidor MCP | `server.py` | `src/server.ts` | Expone `get_forecast(region)` y `book_slot(operation_key, region, slot)`, vuelve a comprobar los ámbitos y llama al proveedor. |
| Cliente anfitrión | `client.py` | `src/client.ts` | Replica los encabezados, eleva los ámbitos, propaga el contexto de rastreo y reintenta de forma segura las respuestas perdidas. |
| Emisor del laboratorio | `tokens.py` | `src/tokens.ts` | Emite y verifica tokens HS256, y ejecuta un consentimiento falso y un intercambio de códigos. |

## Ejecutar el laboratorio

Desde [`solution/python`](solution/python/README.md), instala el SDK fijado y
ejecuta el cliente anfitrión. Este inicia el proveedor, el servidor MCP y el gateway
en puertos de loopback libres.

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
| `same_trace` | El tramo del servidor comparte el ID de rastreo del anfitrión. |
| `provider hop` | El anfitrión envió `tenant=contoso,user.email=alice@example.com`. Solo el `tenant` miembro de la lista de permitidos llegó al proveedor. |
| `step-up consent` | El token tenía `forecast:read`. El `book_slot` desafío solicitó `slots:book`, y el cliente solicitó la unión de ambos. |
| `book_slot` | El gateway descartó la primera respuesta después de confirmar la reserva. El reintento usó un nuevo ID de solicitud y la misma clave de operación, así que el almacén reprodujo la reserva en lugar de crear una segunda. |

La solución en TypeScript solo tiene pruebas. Desde
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Comprobar los encabezados de enrutamiento contra el cuerpo

Un cliente Streamable HTTP envía estos encabezados en cada POST. Un gateway puede
leerlos sin analizar JSON, así que primero debe demostrar que son correctos.

| Encabezado | Origen en el cuerpo | Obligatorio en |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Cada solicitud |
| `Mcp-Method` | `method` | Cada solicitud |
| `Mcp-Name` | `params.name` | `tools/call` y `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Un método que no nombra nada, como `tools/list` o `server/discover`, no tiene
`Mcp-Name`, y el gateway lo acepta:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Parte de una solicitud válida y cambia una cosa; el gateway la rechaza
antes de reenviar nada. Son los mismos casos negativos que el ejemplo de seguridad
[2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
envía a su servidor:

| Cambio en una solicitud válida | Resultado | Prueba de Python |
| --- | --- | --- |
| Quitar `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Enviar `Mcp-Method: tools/list` con un `tools/call` cuerpo | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Enviar `tools/call` sin `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Enviar `resources/read` con `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Quitar `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Enviar `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` con `data.supported` | `test_older_protocol_version_rejected_400_32022` |

La solicitud válida `tools/list` anterior, sin `Mcp-Name`, es
`test_tools_list_without_mcp_name_passes`.

Para `resources/read`, `Mcp-Name` incluye el URI, por ejemplo
`Mcp-Name: forecast://regions`. Un valor que no se puede transmitir como ASCII simple usa
el marcador `=?base64?...?=` , y el gateway lo decodifica antes de compararlo.

El gateway ejecuta sus comprobaciones en un orden fijo, y cada fallo detiene la
solicitud antes de que se reenvíe nada:

1. Rechaza un `Origin` (403)navegador, un cuerpo que no sea JSON (415)o un cuerpo de más de
   64 KB (413).
2. Autentica el token bearer (401).
3. Analiza una solicitud JSON-RPC (`-32700` o `-32600`).
4. Rechaza un encabezado de enrutamiento repetido, un `MCP-Protocol-Version`
   (`-32020`)ausente o una versión que el gateway no admite (`-32022`).
5. Comprueba `Mcp-Method` y `Mcp-Name` contra el cuerpo (`-32020`).
6. Busca la herramienta o el método en la política del gateway. Todo lo que no esté en la lista se
   403 `access_denied`.
7. Comprueba cada encabezado `Mcp-Param-*` contra los argumentos de la herramienta (`-32020`).
8. Comprueba los ámbitos (403 `insufficient_scope`).
9. Registra un tramo del gateway y reenvía los bytes validados.

Un encabezado que no coincida con el cuerpo provoca un HTTP 400 y un error JSON-RPC,
por ejemplo:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Replicar un argumento no secreto con `Mcp-Param-Region`

Un servidor puede pedir a los clientes que copien un argumento de herramienta en un `Mcp-Param-{Name}`
encabezado. La región del pronóstico no es secreta, así que el servidor Python la anota:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` y luego devuelve este esquema de propiedades, y el cliente envía
`Mcp-Param-Region: north` en cada llamada:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

La especificación invalida una anotación cuando su valor está vacío, no es
un token RFC 9110 o repite otra anotación sin distinguir entre mayúsculas y minúsculas. También
es inválida en un `number`, `object`o `array` parámetro, o en una propiedad
a la que se llega mediante `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
o `$ref`. Los clientes deben eliminar de su lista de herramientas cualquier herramienta que tenga una anotación inválida.
El SDK de Python va más allá y se niega a registrar la herramienta.

> [!IMPORTANT]
> Los proxies, los balanceadores de carga y los registros pueden ver los valores de los encabezados. Nunca anotes una
> contraseña, clave de API, token ni dato personal. La especificación dice que los servidores
> **NO DEBERÍAN** hacerlo.

El gateway también reenvía un encabezado `Mcp-Param-*` que no reconoce, tal como exige la
especificación, pero ese encabezado nunca cambia una decisión de política.

## Autenticar y, luego, autorizar a partir del cuerpo

El gateway ejecuta dos comprobaciones separadas, y una prueba cubre cada fallo por
separado.

**La autenticación** responde a «¿Quién está llamando?». El gateway verifica la
firma, `iss`, `aud`y `exp`. Un token de otro emisor falla incluso
si incluye todos los ámbitos, y un token emitido para otro recurso falla
porque la audiencia debe ser la URL de este gateway. Ambos reciben 401 `invalid_token`.
Una solicitud sin token recibe 401 sin código de error, además de `scope` y
`resource_metadata` para que el cliente sepa por dónde empezar:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**La autorización** responde a «¿Puede esta persona que llama hacer lo que pide el cuerpo?». El gateway
lee el nombre de la herramienta del cuerpo (después de confirmar que los encabezados coinciden con él) y
busca el ámbito requerido. `slots:admin` implica `slots:book`, porque
los servidores deben tener en cuenta las jerarquías de ámbitos. La ausencia de un ámbito genera un único
desafío que enumera todos los ámbitos que requiere la operación:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Los encabezados proyectados nunca autorizan. Una solicitud cuyos encabezados indican
`get_forecast` mientras que el cuerpo llama a `book_slot` falla la comprobación de encabezados antes de que se ejecute
cualquier lógica de ámbitos. La identidad de quien llama proviene únicamente de la `sub`
reclamación del token. El gateway ignora `clientInfo` y reenvía solo una lista de permitidos de
encabezados, así que un encabezado como `X-User: admin` nunca llega al servidor.

El servidor MCP vuelve a validar el mismo token y a comprobar los ámbitos, así que una solicitud
que evite el gateway tampoco puede hacer más de lo que permite su token. Cuando el
servidor llama al proveedor, usa sus propias credenciales, nunca el token del usuario.

## Elevar permisos cuando falta un ámbito

Cuando el anfitrión recibe `403 insufficient_scope`, hace lo siguiente:

1. Lee `scope` del desafío.
2. Solicita la unión de los ámbitos que pidió antes y los ámbitos del desafío.
   En Python, `union_scopes()` de `mcp.client.auth.utils` se encarga de esto.
3. Ejecuta el consentimiento. El emisor del laboratorio llama a una función de devolución de llamada de consentimiento que una prueba puede configurar
   para aprobar, rechazar o conceder solo algunos ámbitos.
4. Valida `iss` en la respuesta de autorización frente al emisor registrado
   antes de canjear el código (RFC 9207).
5. Reintenta una vez la solicitud original con el nuevo token y un nuevo ID de solicitud.

El cliente permite un único paso de autorización adicional por servidor y operación. Si el usuario
se niega, el cliente genera `StepUpDeclined`, conserva su token actual y
no vuelve a solicitar autorización para esa operación. Las llamadas que el token anterior ya
permitía siguen funcionando. Si el emisor concede solo algunos ámbitos, el reintento
vuelve a fallar y el cliente se detiene en lugar de entrar en un bucle.

> [!NOTE]
> El emisor de laboratorio no tiene redirección del navegador, PKCE, descubrimiento ni registro de clientes. Solo muestra el consentimiento, la unión,
> la lógica de reintento `iss`y
> Usa [el ejemplo de autorización CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> o un proveedor de identidad real para el flujo completo del código de autorización.

## Propagar un seguimiento a través del salto MCP

El host incluye el contexto de seguimiento de W3C en la solicitud `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Cada salto inicia un intervalo secundario con el mismo ID de seguimiento y un nuevo ID de intervalo:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Los intervalos del gateway y del servidor son hermanos porque el gateway reenvía el
cuerpo sin modificar, así que `_meta.traceparent` sigue haciendo referencia al intervalo del host. Para que el
gateway fuera el padre del servidor, tendría que reescribir el cuerpo que acaba de
validar.

En el salto al proveedor, el servidor envía el seguimiento en encabezados HTTP estándar. Solo
lo reenvía `tracestate` si está `traceparent` analizado, y solo conserva
las claves de baggage permitidas. Elimina las propiedades de miembro delimitadas por punto y coma
porque la lista de permitidos de claves no autoriza esas propiedades. Esto descarta
`user.email` tanto como miembro independiente como propiedad de `tenant`. Un valor mal formado de
`traceparent` no hace que falle la llamada. El servidor inicia un seguimiento nuevo y descarta
`tracestate`, tal como exige W3C Trace Context.

## Reintentar una respuesta perdida sin provocar un segundo efecto secundario

El 2026-07-28, una secuencia de respuesta defectuosa pierde la solicitud en curso. No hay
reproducción de `Last-Event-ID` El cliente debe volver a enviar la solicitud con un nuevo
ID de solicitud, por lo que tu aplicación debe hacer que el reintento sea seguro.

El gateway de prueba reenvía una `book_slot` llamada, permite que se confirme la reserva y
luego devuelve una secuencia de eventos vacía. El cliente no recibe respuesta y genera
`ResponseLost`. Después envía los mismos argumentos, incluido el mismo
`operation_key`, con un nuevo ID de JSON-RPC. El almacén de reservas usa como clave al llamante
y la clave de operación, por lo que devuelve la primera reserva con `replayed: true`
en lugar de reservar de nuevo. Una prueba correspondiente muestra que una clave nueva reservaría
dos veces, y otra muestra que reutilizar una clave con argumentos diferentes provoca un error.

> [!TIP]
> Genera la clave de operación una sola vez para cada intención del usuario, antes del primer
> intento, y reutilízala en cada reintento de esa intención.

## Requisitos normativos y práctica de laboratorio

| Regla | Nivel | Fuente | Evidencia del laboratorio |
| --- | --- | --- | --- |
| Enviar `Mcp-Method` en cada solicitud y `Mcp-Name` en `tools/call`, `resources/read`, y `prompts/get` | OBLIGATORIO | [Encabezados de solicitud estándar](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Pruebas de enrutamiento |
| Rechazar con 400 un encabezado de enrutamiento ausente o que no coincida y `-32020` | DEBE | [Validación del servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Pruebas de enrutamiento |
| Un intermediario que dependa de encabezados reflejados rechaza una versión ausente o anterior | DEBERÍA | [Validación del servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Pruebas de versión |
| Los servidores pueden anotar parámetros; los clientes reflejan esas anotaciones y descartan las herramientas con anotaciones no válidas | PUEDE / DEBE | [Encabezados personalizados de los parámetros de la herramienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` pruebas |
| No anotar parámetros confidenciales | NO DEBERÍA | [Herramientas: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` es el único valor anotado |
| Validar los valores de los encabezados frente al cuerpo; reenviar los encabezados `Mcp-Param-*` no reconocidos | DEBE | [Comportamiento del servidor para encabezados personalizados](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` pruebas |
| Validar el encabezado `Origin` y rechazar los valores no válidos con 403 | DEBE | [Seguridad y endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Prueba de origen |
| Validar la audiencia del token; devolver 401 para un token no válido o caducado | DEBE | [Gestión de tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Pruebas de autenticación |
| No pasar el token del cliente a una API ascendente | NO DEBE | [Consideraciones de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Prueba de credenciales del proveedor |
| Devolver 403 con `insufficient_scope`, `scope`y `resource_metadata`, indicando todos los ámbitos necesarios en un solo desafío | DEBERÍA | [Errores de ámbito insuficiente en tiempo de ejecución](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Pruebas de ámbitos |
| Tener en cuenta las jerarquías de ámbitos | DEBE | [Flujo de autorización adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` prueba |
| Solicitar la unión de ámbitos, reintentar como máximo unas pocas veces y llevar un registro de los intentos | DEBERÍA | [Flujo de autorización adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Pruebas del paso de autorización adicional |
| Validar un `iss` presente antes de canjear el código | DEBE | [Validación de la respuesta de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Pruebas de RFC 9207 |
| Cuando estén presentes, `traceparent`, `tracestate`y `baggage` seguir los formatos de W3C | DEBE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Pruebas de seguimiento |
| Volver a emitir una solicitud de una secuencia defectuosa con un nuevo ID de solicitud | DEBE | [Elemento 9 del registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Pruebas de respuestas perdidas |
| Denegar herramientas desconocidas, permitir solo los encabezados reenviados, filtrar baggage y usar una clave de operación | Práctica | Este laboratorio | Todos los grupos de pruebas |

## Asignar las comprobaciones a Azure API Management (opcional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) presenta las mismas comprobaciones como una política de Azure API
Management, siguiendo
[Configurar el límite de APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Utiliza `validate-jwt` para la autenticación, analiza el cuerpo con
`preserveContent: true`, compara `Mcp-Method`, `Mcp-Name`y
`Mcp-Param-Region` con el cuerpo, comprueba los ámbitos del token validado y
reenvía la solicitud con `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` es una opción electiva no probada. No se implementó ni ejecutó. Pruébala
> en una instancia de API Management que no sea de producción antes de confiar en ella. Las
> pruebas de Python y TypeScript son el comportamiento de referencia.

## Diferencias entre los SDK que notarás

- **Anotaciones no válidas:** Python genera `InvalidSignature` al registrar
  la herramienta. TypeScript 2.4.0 registra una advertencia y, aun así, la registra; por eso, la
  prueba de TypeScript comprueba el propio analizador de anotaciones del gateway.
- **Comprobaciones de enrutamiento:** La comprobación de `classify_inbound_request()` de Python `Mcp-Name`.
  El SDK de TypeScript mantiene internamente sus comprobaciones de presencia y nombre, así que
  `src/gateway.ts` las realiza por sí mismo.
- **Desafío por ausencia de token:** Ambos gateways de laboratorio no envían ningún código de error cuando falta el
  token, tal como recomienda la sección 3.1 de RFC 6750. El propio
  del SDK de TypeScript `requireBearerAuth` añade `invalid_token`.
- **Topología:** Python ejecuta el gateway, el servidor y el proveedor como tres escuchas
  de loopback. TypeScript solo ejecuta el gateway en loopback y llama al
  servidor y al proveedor en el mismo proceso.

## Verificar el comportamiento

Python tiene 44 pruebas en `test_gateway.py`, y TypeScript tiene 27 pruebas en
`test/gateway.test.ts`. Se ejecutan sin conexión y usan puertos de loopback efímeros.

| Criterio | Prueba de Python | Prueba de TypeScript |
| --- | --- | --- |
| Una solicitud válida sin `Mcp-Name` se acepta | `test_tools_list_without_mcp_name_passes` | «tools/list sin Mcp-Name se acepta» |
| `Mcp-Name` es el URI de `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | No implementado |
| Si falta `Mcp-Method` o no coincide, se devuelve 400 y `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «si falta Mcp-Method se rechaza con 400 y -32020», «se rechaza Mcp-Method si no coincide con el cuerpo» |
| Si falta `Mcp-Name` o no coincide, se rechaza y no se reenvía | `test_missing_mcp_name_on_tools_call_rejected` | «se rechaza Mcp-Name si no coincide con el cuerpo y no se reenvía», «una llamada a tools/sin Mcp-Name se rechaza y no se reenvía» |
| Se comprueba la versión del protocolo | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «si falta la versión del protocolo, se devuelve -32020; si es anterior, se devuelve -32022» |
| Se rechazan los encabezados repetidos, `Origin`y las solicitudes GET | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «se rechaza un encabezado de enrutamiento repetido» |
| Una anotación `Mcp-Param-Region` válida se refleja y se valida | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «el esquema indicado incluye x-mcp-header y el cliente del SDK lo refleja» |
| Se rechaza una anotación no válida | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «anotaciones x-mcp-header válidas y no válidas» |
| Se rechaza un encabezado/si no coincide con el cuerpo o falta `Mcp-Param` el encabezado | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «se rechaza y no se reenvía un encabezado Region que no coincide con el cuerpo», «se rechaza si falta el encabezado Region» |
| Un encabezado `Mcp-Param` no reconocido se reenvía y no concede nada | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | No implementado |
| Autenticación: token, emisor, audiencia, caducidad o firma ausentes | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «si falta el token, se devuelve 401 con metadatos del recurso y sin código de error», «un token del emisor equivocado obtiene 401 aunque incluya todos los ámbitos», «un token para otro recurso obtiene 401», «un token caducado obtiene 401» |
| Autorización: ámbitos, independientes del emisor | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «si falta un ámbito, se devuelve 403 insufficient_scope con el ámbito que se debe solicitar» |
| Los encabezados proyectados y `clientInfo` no autorizan | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «los encabezados proyectados no autorizan: los encabezados indican una herramienta permitida, pero el cuerpo indica otra», «la identidad proviene del token, no de clientInfo ni de un encabezado» |
| El servidor vuelve a comprobar los ámbitos | `test_server_rechecks_scope_when_gateway_bypassed` | «el servidor vuelve a comprobar los ámbitos cuando se omite el gateway» |
| Paso de autorización adicional: desafío, consentimiento, unión y un reintento | `test_step_up_challenge_consent_union_and_single_retry` | «desafío, consentimiento, unión de ámbitos y un reintento» |
| Si se rechaza el paso de autorización adicional, se conserva el acceso existente y no se entra en un bucle | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «si se rechaza, se conserva el acceso existente y no se entra en un bucle» |
| Los reintentos del paso de autorización adicional tienen un límite | `test_step_up_bounded_when_issuer_grants_subset` | «los reintentos tienen un límite cuando el emisor concede solo un subconjunto» |
| RFC 9207 `iss` se comprueba antes del intercambio del código | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: un valor iss incorrecto o ausente detiene el proceso antes del intercambio del token» |
| Mismo ID de seguimiento y relaciones de parentesco correctas hasta el proveedor | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «mismo ID de seguimiento, nuevos ID de intervalo, tracestate conservado y baggage confidencial descartado» |
| `tracestate` conservado, baggage confidencial descartado y token del usuario no reenviado | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «mismo ID de seguimiento, nuevos ID de intervalo, tracestate conservado y baggage confidencial descartado» |
| Un `traceparent` mal formado inicia un seguimiento nuevo | `test_malformed_traceparent_starts_new_trace_not_rejected` | «un traceparent mal formado inicia un seguimiento nuevo en lugar de hacer que falle la llamada» |
| Respuesta perdida: nuevo ID, misma clave, un solo efecto secundario, sin `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «nuevo ID de solicitud, misma clave de operación, una reserva» |
| Una respuesta perdida sin reintentos restantes genera `ResponseLost` | `test_fresh_key_retry_would_double_book` | «una respuesta perdida se muestra como ResponseLost cuando se agotan los reintentos» |
| Una clave nueva crea dos reservas, y reutilizar una clave con argumentos nuevos falla | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | No implementado |
| El resultado de demostración documentado coincide | `test_documented_demo_output` | No aplicable |

## Qué no abarca este laboratorio

- Un proveedor de identidad real, redirecciones del navegador, PKCE, descubrimiento del servidor de autorización
  , registro de clientes y tokens de actualización.
- Un SDK y un exportador de OpenTelemetry. El laboratorio registra los spans en memoria para que las pruebas
  puedan verificarlos.
- Almacenamiento en caché de respuestas en la pasarela. Comprueba el `cacheScope` antes de que un
  intermediario compartido lo almacene en caché.
- La extensión Tasks, la limitación de velocidad y la gestión de claves en producción.

## Procedencia de las fuentes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, y
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (rechaza un valor no válido `x-mcp-header` al registrarlo) y
  `src/mcp/client/auth/utils.py` (`union_scopes` y
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) y
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Los patrones del laboratorio siguen `02-Security/samples/cimd-dcr-auth` en este
  repositorio, sin modificarlo.
- [Transporte HTTP transmisible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  y el [registro de cambios del 28-07-2026](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Contexto de rastreo de W3C](https://www.w3.org/TR/trace-context/),
  [Equipaje de W3C](https://www.w3.org/TR/baggage/), y
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Volver a las [lecciones de Temas avanzados](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->