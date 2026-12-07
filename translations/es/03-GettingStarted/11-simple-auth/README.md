# Autenticación simple

Esta lección se basa en la [especificación de MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Estimación de planificación:** 60–120 minutos, sin incluir la configuración.
**Requisito previo:** [Seguridad de MCP](../../02-Security/README.md) y un
servidor MCP local en funcionamiento.

**Recorrido:** [Anterior: Seguridad de MCP](../../02-Security/README.md) |
[Siguiente: OAuth para MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Esta lección presenta las credenciales y la validación de tokens antes de la
lección sobre OAuth. Un servidor de autorización emite tokens de acceso; el servidor
MCP es un servidor de recursos que los valida antes de conceder acceso. El ejemplo
de Python requiere un emisor externo. Los ejemplos de TypeScript usan credenciales
locales para la enseñanza y no son una implementación completa de OAuth.

## Autenticación, ¿a qué nos referimos?

«Auth» es la abreviatura de autenticación y autorización. La idea es que debemos hacer dos cosas:

- **La autenticación** establece la identidad de quien realiza una llamada.
- **La autorización** es el proceso de averiguar si un usuario debería tener acceso a los recursos específicos que solicita, por ejemplo, estos pedidos o estos productos, o si se le permite leer el contenido pero no eliminarlo, por poner otro ejemplo.

## Credenciales: cómo le decimos al sistema quiénes somos

Un cliente presenta una credencial a un servidor. Algunos ejemplos son una contraseña, una
clave de API o un token de acceso. Una clave de API o un token de portador no necesariamente identifica
a una persona en particular.

Esto implica enviarla mediante un encabezado llamado «Authorization», así:

```http
Authorization: Bearer secret123
```

Esto muestra una credencial de portador en un ejemplo sencillo, no la autenticación HTTP Basic. Basic usa un formato de encabezado diferente, `Authorization: Basic <base64(username:password)>`. Nunca incluyas ningún tipo de secreto en el código de una aplicación real. El flujo general funciona de la siguiente manera:

El usuario solicita datos al cliente. El cliente envía la solicitud y su
credencial al servidor. El servidor devuelve los datos o responde con
401 si la credencial no es válida.

```mermaid
sequenceDiagram
   participant User
   participant Client
   participant Server

   User->>Client: show me data
   Client->>Server: show me data, here's my credential
   Server-->>Client: 1a, I know you, here's your data
   Server-->>Client: 1b, I don't know you, 401 
```

Una capa de autenticación verifica las credenciales antes de que se ejecute el controlador MCP.
El [ejercicio de Python](#-2--implement-a-middleware-for-the-server) configura
el SDK para validar los tokens proporcionados por el emisor y exigir el ámbito `Admin.Write`.
También comprueba que una solicitud sin credenciales reciba un desafío 401.
El [ejercicio del cliente TypeScript](#-3--send-web-request-with-credential-via-header)
envía un token de portador al servidor local para la enseñanza.

En cambio, el ejemplo básico de Python requiere `mcp:read`; solicita un token con el
ámbito que exige el servidor que estés ejecutando.

El servidor rechaza las credenciales ausentes o no válidas con 401. Una credencial válida
que carezca de permisos puede recibir 403.

## Ejercicio: Implementar la autenticación

Pongamos en práctica lo que sabemos e intentemos implementarlo. Este es el plan:

Servidor

- Crear un servidor web y una instancia de MCP.
- Implementar un middleware para el servidor.

Cliente 

- Enviar una solicitud web con una credencial en el encabezado.

### -1- Crear un servidor web y una instancia de MCP

> [!NOTE]
> Los ejemplos de TypeScript usan el SDK modular 2.4.0 con solicitudes
> `2026-07-28` autenticadas e independientes. No hay un protocolo de enlace de inicialización
> ni un identificador de sesión de protocolo. Consulta
> [Novedades de MCP: la especificación del 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

En el primer paso, debemos crear la instancia del servidor web y el servidor MCP.

**Python**

Crea un servidor MCP con las interfaces de autenticación del SDK de Python 2.3.0
y ejecuta su aplicación HTTP sin estado. Sigue la
[configuración del ejemplo básico](./code/basic/python/README.md) o la
[configuración de la solución](./solution/python/README.md) en un entorno aparte.

```python
"""An OAuth protected MCP resource server; tokens come from an external issuer."""

from datetime import datetime, timezone
import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import AnyHttpUrl
from mcp.server import MCPServer
from mcp.server.auth.settings import AuthSettings
from mcp.server.transport_security import TransportSecuritySettings

from util import JWTVerifier


def create_server(issuer: str, resource: str, jwks_url: str) -> MCPServer:
    """Configure the verifier and RFC 9728 metadata together."""
    server = MCPServer(
        "Protected clock",
        token_verifier=JWTVerifier(issuer, resource, jwks_url),
        auth=AuthSettings(
            issuer_url=AnyHttpUrl(issuer),
            resource_server_url=AnyHttpUrl(resource),
            required_scopes=["Admin.Write"],
            validate_token_resource=True,
        ),
    )

    @server.tool()
    def get_time() -> dict[str, str | float]:
        """Return the current UTC time to authorized callers."""
        now = datetime.now(timezone.utc)
        return {"current_time": now.isoformat(), "timezone": "UTC", "timestamp": now.timestamp()}

    return server


security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


if __name__ == "__main__":
    load_dotenv(Path(__file__).with_name(".env"))
    mcp = create_server(os.environ["OAUTH_ISSUER"], os.environ["MCP_RESOURCE"], os.environ["OAUTH_JWKS_URL"])
    mcp.run(
        transport="streamable-http", host="127.0.0.1", port=8000,
        stateless_http=True, transport_security=security,
    )
```

En este código:

- Configuramos el verificador, el ámbito requerido y los metadatos del recurso protegido.
- Registramos una herramienta de reloj y ejecutamos el servidor en la interfaz de bucle local con comprobaciones de Host y Origin.

**TypeScript**

Aquí creamos una instancia de servidor MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Usa `createMcpHandler` para crear un servidor nuevo para cada solicitud. Autentica antes de reenviar a `toNodeHandler`; no almacenes transportes de sesión:

```typescript
import { createServer } from "node:http";
import { timingSafeEqual } from "node:crypto";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { localhostHostValidation, toNodeHandler } from "@modelcontextprotocol/node";

const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN to a random local teaching token");
const expected = Buffer.from(`Bearer ${token}`);
const port = Number(process.env.PORT ?? 8000);
const allowedOrigins = new Set([`http://127.0.0.1:${port}`, `http://localhost:${port}`]);
const validHost = localhostHostValidation();
const handler = toNodeHandler(createMcpHandler(() => {
  const server = new McpServer({ name: "example-server", version: "1.0.0" });
  server.registerTool("get-current-time", { description: "Get the current UTC time" }, async () => ({
    content: [{ type: "text", text: new Date().toISOString() }],
  }));
  return server;
}, { legacy: "reject" }), { onerror: console.error });

createServer(async (req, res) => {
  if (!validHost(req, res)) return;
  if (req.headers.origin && !allowedOrigins.has(req.headers.origin)) {
    res.writeHead(403).end("Forbidden origin");
    return;
  }
  const supplied = Buffer.from(req.headers.authorization ?? "");
  if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
    res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
    return;
  }
  if (req.url !== "/mcp") { res.writeHead(404).end("Not found"); return; }
  await handler(req, res);
}).listen(port, "127.0.0.1", () => console.error(`MCP listening on http://127.0.0.1:${port}/mcp`));
```

El controlador atiende HTTP moderno por solicitud. No inicializa sesiones ni abre flujos GET independientes.

A continuación, valida la credencial entrante antes de gestionar las solicitudes MCP.

### -2- Implementar un middleware para el servidor

La capa de autenticación comprueba el encabezado `Authorization` antes de que una solicitud
pueda enumerar herramientas, leer un recurso o invocar otra funcionalidad de MCP. El SDK de Python
proporciona esta capa; el ejemplo de TypeScript realiza su propia comprobación local del token.

**Python**

El SDK proporciona la capa de autenticación. Con el servidor en funcionamiento, comprueba una
solicitud que omita el encabezado `Authorization`:

```python
import httpx2

response = httpx2.post(
    "http://127.0.0.1:8000/mcp",
    headers={
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2026-07-28",
        "Mcp-Method": "server/discover",
    },
    json={
        "jsonrpc": "2.0", "id": 1, "method": "server/discover",
        "params": {"_meta": {
            "io.modelcontextprotocol/protocolVersion": "2026-07-28",
            "io.modelcontextprotocol/clientCapabilities": {},
        }},
    },
)
assert response.status_code == 401
assert "resource_metadata=" in response.headers["WWW-Authenticate"]
```

Aquí enviamos un mensaje 401 de acceso no autorizado porque el cliente no supera la autenticación.

Una credencial no válida también debería devolver 401 Unauthorized. Una credencial válida
sin permisos puede recibir 403 Forbidden. Configura el verificador del SDK:

```python
import os
from pydantic import AnyHttpUrl
from mcp.server import MCPServer
from mcp.server.auth.settings import AuthSettings
# Use the verifier in solution/python/util.py, not a fixed-token lookup.
from util import JWTVerifier

issuer = os.environ["OAUTH_ISSUER"]
resource = os.environ["MCP_RESOURCE"]
server = MCPServer(
    "Protected clock",
    token_verifier=JWTVerifier(issuer, resource, os.environ["OAUTH_JWKS_URL"]),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl(issuer), resource_server_url=AnyHttpUrl(resource),
        required_scopes=["Admin.Write"], validate_token_resource=True,
    ),
)
```

La implementación de `JWTVerifier` en la solución valida el emisor,
la audiencia, la firma, el vencimiento y las declaraciones requeridas mediante el JWKS del emisor
(conjunto de claves web JSON):

```python
"""Verify access tokens with the configured authorization server's JWKS."""

import asyncio
import logging
from urllib.parse import urlparse

import jwt
from jwt import PyJWKClient
from jwt.exceptions import InvalidTokenError, PyJWKClientError
from mcp.server.auth.provider import AccessToken, TokenVerifier

logger = logging.getLogger(__name__)


class JWTVerifier(TokenVerifier):
    """An SDK TokenVerifier using RS256, issuer, audience, expiry and scopes."""

    def __init__(self, issuer: str, resource: str, jwks_url: str) -> None:
        parsed = urlparse(jwks_url)
        if parsed.scheme != "https" and not (
            parsed.scheme == "http" and parsed.hostname in {"127.0.0.1", "localhost"}
        ):
            raise ValueError("JWKS requires HTTPS (HTTP is allowed only on loopback)")
        self.issuer = issuer
        self.resource = resource
        self.keys = PyJWKClient(jwks_url, timeout=10)

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            key = await asyncio.to_thread(self.keys.get_signing_key_from_jwt, token)
            claims = jwt.decode(
                token, key.key, algorithms=["RS256"],
                issuer=self.issuer, audience=self.resource,
                options={"require": ["iss", "aud", "exp", "iat", "sub", "client_id", "scope"]},
            )
            if not all(isinstance(claims[name], str) and claims[name] for name in (
                "iss", "sub", "client_id",
            )) or not isinstance(claims["scope"], str):
                raise jwt.InvalidTokenError("Invalid identity or scope claims")
            return AccessToken(
                token=token, client_id=claims["client_id"], subject=claims["sub"],
                scopes=claims["scope"].split(), expires_at=int(claims["exp"]),
                resource=self.resource, claims=claims,
            )
        except (InvalidTokenError, PyJWKClientError, ValueError, TypeError):
            logger.warning("Access token verification failed")
            return None
```

Mantén las credenciales fuera del código fuente y configura el emisor de confianza y
sus claves mediante una configuración de despliegue de confianza.

**TypeScript**

El servidor HTTP de Node anterior comprueba las credenciales antes de reenviar las solicitudes.

Debemos:

- Interactuar con la variable de solicitud para comprobar la credencial recibida en la propiedad `Authorization`.
- Validar la credencial y, si es válida, permitir que la solicitud continúe y que la solicitud MCP del cliente haga lo que corresponda (por ejemplo, enumerar herramientas, leer un recurso o cualquier otra operación relacionada con MCP).

Primero, exige un token de enseñanza del lado del servidor al iniciar:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

A continuación, compara la credencial de la solicitud y rechaza las credenciales ausentes o no válidas:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Una credencial no válida devuelve 401. Una credencial válida que no tenga permisos suficientes para una operación devuelve 403.

Una solicitud aceptada continúa hasta el controlador MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Hemos configurado el servidor web para que acepte un middleware que compruebe la credencial que, esperamos, nos envíe el cliente. ¿Y el cliente?

### -3- Enviar una solicitud web con una credencial en el encabezado

Debemos asegurarnos de que el cliente envíe la credencial en el encabezado. Como usaremos un cliente MCP para hacerlo, debemos averiguar cómo se hace.

**Python**

Para el cliente, debemos pasar un encabezado con nuestra credencial, así:

```python
"""Use an issuer-provided token bound to this MCP resource (RFC 8707)."""

import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from mcp.types import DiscoverResult


async def main(env_file: Path | None = None) -> None:
    load_dotenv(env_file or Path(__file__).with_name(".env"))
    async with httpx2.AsyncClient(
        headers={"Authorization": f"Bearer {os.environ['MCP_ACCESS_TOKEN']}"},
        timeout=httpx2.Timeout(30, read=300),
    ) as http:
        transport = streamable_http_client(os.environ["MCP_RESOURCE"], http_client=http)
        async with Client(transport, mode="2026-07-28") as client:
            discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
            client.session.adopt(discovery)
            result = await client.call_tool("get_time", {})
            if result.is_error:
                raise RuntimeError(str(result.content))
            print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Observa cómo rellenamos la propiedad `headers` del cliente HTTP de esta forma: `headers={"Authorization": f"Bearer {token}"}`. En el SDK de Python 2.x, los encabezados, los tiempos de espera y la autenticación se configuran en el elemento `httpx2.AsyncClient` que pasas a `streamable_http_client`.

**TypeScript**

Podemos resolverlo en dos pasos:

1. Rellenar un objeto de configuración con nuestra credencial.
2. Pasar el objeto de configuración al transporte.

```typescript
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";

const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN to the same local teaching token as the server");
const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
try {
  await client.connect(new StreamableHTTPClientTransport(new URL("http://127.0.0.1:8000/mcp"), {
    requestInit: { headers: { Authorization: `Bearer ${token}` } },
  }));
  console.log("Available tools:", (await client.listTools()).tools.map(tool => tool.name));
  console.log("Tool result:", await client.callTool({ name: "get-current-time", arguments: {} }));
} finally {
  await client.close();
}
```

Como puedes ver arriba, tuvimos que crear un objeto `options` y colocar nuestros encabezados en la propiedad `requestInit`.

IMPORTANTE: Pero ¿cómo podemos mejorarlo? La implementación actual tiene algunos problemas. Para empezar, pasar una credencial así es bastante arriesgado si no tienes HTTPS como mínimo. Aun así, pueden robarte la credencial, así que necesitas un sistema que te permita revocar fácilmente el token y añadir comprobaciones adicionales, como desde qué parte del mundo proviene la solicitud o si ocurre con demasiada frecuencia (comportamiento similar al de un bot); en resumen, hay muchas cuestiones que considerar. 

Este ejemplo local es un punto de partida para aprender, no un diseño de autenticación
para producción. A continuación, explora el formato JSON Web Token (JWT) y las
comprobaciones adicionales que necesita un diseño basado en tokens.

## JSON Web Tokens, JWT

Un JWT contiene declaraciones y suele estar firmado para que el destinatario pueda comprobar su
integridad. Un JWT por sí solo no autentica a quien realiza una llamada ni garantiza una
autorización segura:

- **Valida antes de usar.** Comprueba la firma, el algoritmo permitido, el emisor,
  la audiencia, el vencimiento y cualquier otra declaración que exija tu política. Decodificar un token
  no equivale a validarlo.
- **Limita el acceso.** Comprueba los ámbitos o roles para cada operación. Las declaraciones no
  aplican permisos automáticamente, y un contenido firmado no necesariamente está
  cifrado.
- **Protege las credenciales.** Usa HTTPS fuera del bucle local, evita compartir
  tokens y usa tiempos de vida breves y adecuados para la aplicación.
- **Planifica la revocación.** Un token autocontenido no proporciona automáticamente
  revocación ni introspección. Estas requieren el respaldo del sistema de identidad
  y del servidor de recursos.

Los proveedores de identidad pueden emitir tokens como parte de los flujos de OAuth y OpenID Connect.
Este ejercicio local muestra cómo funcionan los tokens, no un flujo OAuth completo.

## Explorar la validación de JWT

A grandes rasgos, los cambios que debemos hacer son:

- **Aprender a construir un token JWT** y prepararlo para enviarlo del cliente al servidor.
- **Validar un token JWT** y, si es válido, permitir que el cliente acceda a nuestros recursos.
- **Almacenamiento seguro de tokens.** Cómo almacenamos este token.
- **Proteger las rutas.** Debemos proteger las rutas; en nuestro caso, debemos proteger las rutas y las funciones específicas de MCP.
- **Considerar la renovación de tokens.** Un sistema de identidad de producción puede emitir y rotar
  tokens de actualización; este ejercicio local no implementa ese flujo.

### -1- Construir un token JWT

Para empezar, un token JWT tiene las siguientes partes:

- **encabezado**, algoritmo utilizado y tipo de token.
- **carga útil**, declaraciones como sub (el usuario o entidad que representa el token. En un contexto de autenticación, suele ser el ID de usuario), exp (cuándo vence) y role (el rol)
- **firma**, firmada con un secreto o una clave privada.

Para ello, debemos construir el encabezado y la carga útil y codificar el token.

**Python**

```python
"""JWT mechanics only: a generated RSA key is not an OAuth authorization server."""

from datetime import datetime, timedelta, timezone

from cryptography.hazmat.primitives.asymmetric import rsa
import jwt

ISSUER = "https://issuer.example/"
RESOURCE = "http://127.0.0.1:8000/mcp"


def demonstrate() -> dict[str, object]:
    """Sign and verify a short-lived, resource-bound RS256 token locally."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    now = datetime.now(timezone.utc)
    token = jwt.encode(
        {
            "iss": ISSUER, "aud": RESOURCE, "sub": "learner", "client_id": "jwt-lab",
            "scope": "mcp:read", "iat": now, "exp": now + timedelta(minutes=5),
        },
        private_key, algorithm="RS256", headers={"kid": "ephemeral-lab-key"},
    )
    return jwt.decode(
        token, private_key.public_key(), algorithms=["RS256"],
        issuer=ISSUER, audience=RESOURCE,
        options={"require": ["iss", "aud", "sub", "iat", "exp", "client_id", "scope"]},
    )


if __name__ == "__main__":
    print(demonstrate())
```

En el código anterior:

- Firmamos un token usando RS256 y una clave privada RSA generada.
- Añadimos las declaraciones de emisor, audiencia, sujeto, ID de cliente, ámbito, hora de emisión y vencimiento,
  y luego verificamos el token con la clave pública correspondiente.

**TypeScript**

Aquí necesitaremos algunas dependencias que nos ayuden a construir el token JWT.
Sigue la [guía de la solución TypeScript](./solution/typescript/README.md) para
la configuración. Su generador reemplaza `.env.token` sin imprimir el token ni
modificar `.env`. No compartas el token ni confirmes el archivo en el repositorio.
En sistemas POSIX, el generador restringe el acceso a los archivos de tokens nuevos y existentes
para que solo el propietario pueda acceder antes de escribir. En Windows, restringe tú mismo la ACL del archivo;
los bits de modo POSIX no proporcionan protección mediante ACL de Windows.

Dependencias

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Ahora que ya lo tenemos todo listo, creemos el encabezado y la carga útil y, con ellos, el token codificado.

```typescript
import jwt from 'jsonwebtoken';
import fs from 'fs';
import path from 'path';
import { pathToFileURL } from "node:url";
import { config } from "dotenv";

config();
const secretKey = process.env.JWT_SECRET;
if (!secretKey || Buffer.byteLength(secretKey) < 32) {
    throw new Error("Set JWT_SECRET to at least 32 random bytes for this local lesson");
}

export function createToken() {
    // Define the payload
    const payload = {
        sub: '1234567890',
        name: 'User usersson',
        admin: true,
        iat: Math.floor(Date.now() / 1000), // Issued at
        exp: Math.floor(Date.now() / 1000) + 60 * 60, // Expires in 1 hour
        scopes: ["Admin.Write", "User.Read"]
    };

    // Define the header (optional, jsonwebtoken sets defaults)
    const header = {
        alg: 'HS256',
        typ: 'JWT'
    };

    // Create the token
    const token = jwt.sign(payload, secretKey, {
        algorithm: 'HS256',
        header: header,
        issuer: "local-mcp-lesson",
        audience: "http://127.0.0.1:8000/mcp"
    });

    const fd = fs.openSync(path.join(process.cwd(), '.env.token'), 'w', 0o600);
    try {
        if (process.platform !== "win32") fs.fchmodSync(fd, 0o600);
        fs.writeFileSync(fd, `token=${token}\n`);
    } finally {
        fs.closeSync(fd);
    }
    console.log('Token stored in .env.token; keep this file private.');
}

export function verifyToken(token: string): { name: string; scopes: string[] } | null {
    try {
        const decoded = jwt.verify(token, secretKey, {
            algorithms: ["HS256"],
            issuer: "local-mcp-lesson",
            audience: "http://127.0.0.1:8000/mcp",
        });
        if (typeof decoded === "string" || typeof decoded.name !== "string"
            || !Array.isArray(decoded.scopes) || !decoded.scopes.every(scope => typeof scope === "string")) {
            console.error("Token has invalid name or scopes");
            return null;
        }
        return { name: decoded.name, scopes: decoded.scopes };
    } catch (err) {
        console.error('Token verification failed:', err);
        return null;
    }
}

// if run as script, create a token
if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
    createToken();
}
```

Este token está:

Firmado con HS256
Válido durante 1 hora
Incluye declaraciones como sub, name, admin, iat y exp.

### -2- Validar un token

También debemos validar un token; esto es algo que deberíamos hacer en el servidor para asegurarnos de que lo que nos envía el cliente sea realmente válido. Hay muchas comprobaciones que deberíamos realizar, desde validar su estructura hasta comprobar su validez. También te recomendamos añadir otras comprobaciones para verificar si el usuario está en tu sistema y más.

Para validar un token, debemos decodificarlo para poder leerlo y empezar a comprobar su validez:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

La función `demonstrate` verifica la firma con la clave pública y
comprueba las declaraciones configuradas. Los errores de validación generan una excepción.

**TypeScript**

Aquí debemos llamar a `jwt.verify` para obtener una versión decodificada del token que podamos analizar más a fondo. Si esta llamada falla, significa que la estructura del token es incorrecta o que ya no es válido. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTA: como se mencionó anteriormente, deberíamos realizar comprobaciones adicionales para asegurarnos de que este token corresponde a un usuario de nuestro sistema y de que el usuario tiene los permisos que afirma tener.

A continuación, veamos el control de acceso basado en roles, también conocido como RBAC.

## Añadir control de acceso basado en roles

La idea es expresar que los distintos roles tienen permisos diferentes. Por ejemplo, suponemos que un administrador puede hacer todo, que un usuario normal puede leer y escribir y que un invitado solo puede leer. Por lo tanto, estos son algunos niveles de permiso posibles:

- Admin.Write 
- User.Read
- Guest.Read

Los roles y los ámbitos OAuth no son lo mismo: un sistema de identidad puede asignar roles a
ámbitos, pero los siguientes ejemplos comprueban ámbitos, en lugar de implementar esa
asignación. Una comprobación aplicada a todo el endpoint afecta a cada solicitud; la autorización
más específica también debe aplicarse a cada operación individual.

**Python**

La [configuración anterior del verificador](#-2--implement-a-middleware-for-the-server)
usa `required_scopes=["Admin.Write"]` para todo el endpoint. Cambia esta
configuración para exigir otro ámbito. Esto no es una comprobación de permisos por herramienta.

Ejecuta el servidor localmente con validación de Host y Origin:

```python
from mcp.server.transport_security import TransportSecuritySettings

security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)
server.run(
    transport="streamable-http", host="127.0.0.1", port=8000,
    stateless_http=True, transport_security=security,
)
```

**TypeScript**

Este controlador HTTP de Node comprueba el token antes de reenviar cada solicitud.

```typescript
import { createServer } from "node:http";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { localhostHostValidation, toNodeHandler } from "@modelcontextprotocol/node";
import { config } from "dotenv";
import { z } from "zod";
import { verifyToken } from "./util.js";

config();
const port = Number(process.env.PORT ?? 8000);
const allowedOrigins = new Set([`http://127.0.0.1:${port}`, `http://localhost:${port}`]);
const validHost = localhostHostValidation();
const handler = toNodeHandler(createMcpHandler(() => {
  const server = new McpServer({ name: "authorized-files", version: "1.0.0" });
  server.registerTool("process-files", {
    description: "Process the explicitly supplied filenames for this request",
    inputSchema: z.object({ files: z.array(z.enum(["sales1.csv", "sales2.csv", "sales3.csv"])) }),
  }, async ({ files }) => ({
    content: [{ type: "text", text: `Files processed: ${new Set(files).size}` }],
  }));
  return server;
}, { legacy: "reject" }), { onerror: console.error });

createServer(async (req, res) => {
  if (!validHost(req, res)) return;
  if (req.headers.origin && !allowedOrigins.has(req.headers.origin)) {
    res.writeHead(403).end("Forbidden origin"); return;
  }
  const authorization = req.headers.authorization;
  const claims = authorization?.startsWith("Bearer ") ? verifyToken(authorization.slice(7)) : null;
  if (!claims) {
    res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-jwt-lesson"' }).end("Unauthorized"); return;
  }
  if (!["user1", "User usersson"].includes(claims.name) || !claims.scopes.includes("User.Read")) {
    res.writeHead(403).end("Forbidden: unknown user or insufficient scopes"); return;
  }
  if (req.url !== "/mcp") { res.writeHead(404).end("Not found"); return; }
  await handler(req, res);
}).listen(port, "127.0.0.1", () => console.error(`MCP listening on http://127.0.0.1:${port}/mcp`));
```

El controlador usa `verifyToken` y luego comprueba una pequeña lista codificada de usuarios de prueba
y el ámbito `User.Read`. Una aplicación real necesita datos de identidad confiables
y reglas de autorización adecuadas para cada operación.

El cliente envía su JWT generado al controlador local:

```typescript
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";
import { readGeneratedToken } from "./token-file.js";

const token = readGeneratedToken();
const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
try {
  await client.connect(new StreamableHTTPClientTransport(new URL("http://127.0.0.1:8000/mcp"), {
    requestInit: { headers: { Authorization: `Bearer ${token}` } },
  }));
  console.log("Available tools:", await client.listTools());
  console.log("Result:", await client.callTool({
    name: "process-files", arguments: { files: ["sales1.csv", "sales2.csv", "sales3.csv"] },
  }));
} finally {
  await client.close();
}
```

A continuación, comprueba la autorización para una herramienta MCP específica.

### -3- Añadir RBAC a MCP

La autorización también puede variar según la herramienta, el recurso o la solicitud. Este
ejemplo comprueba el ámbito de un token, no directamente un rol. Un sistema basado en roles también
necesitaría una asignación confiable de roles a permisos. El SDK de Python hace que
el token de acceso verificado esté disponible en un controlador de herramientas:

```python
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.mcpserver.exceptions import ToolError

def require_scope(required: str) -> None:
    token = get_access_token()
    if token is None or required not in token.scopes:
        raise ToolError("Insufficient permission")

@server.tool()
def admin_status() -> str:
    require_scope("Admin.Write")
    return "The authenticated caller has Admin.Write."
```

El controlador de TypeScript anterior comprueba `User.Read` para todo el endpoint; no
implementa la autorización por herramienta. Añade una comprobación específica para la solicitud antes de
realizar cualquier operación privilegiada, en lugar de depender únicamente de esa comprobación
del endpoint.

### En resumen

Prueba a aplicar las comprobaciones de autenticación y de ámbitos en las tareas siguientes.

## Tarea 1: Crear un servidor y un cliente MCP usando una credencial bearer

Aquí pondrás en práctica lo que has aprendido sobre el envío de credenciales mediante encabezados.

## Solución 1

[Solución 1](./code/README.md)

## Tarea 2: Actualizar la solución de la Tarea 1 para usar JWT

Toma la primera solución, pero esta vez vamos a mejorarla. 

Sustituye la credencial bearer fija local por el ejercicio de JWT.

## Solución 2

[Solución 2](./solution/README.md)

## Desafío

Añade comprobaciones de ámbito por herramienta, como las de «Añadir RBAC a MCP». Para el
control de acceso basado en roles, define y aplica también una asignación confiable de roles a permisos.

## Resumen

Esta lección presenta la autenticación, la autorización, los tokens web JSON (JWT)
y el control de acceso basado en roles (RBAC). Los ejemplos locales son herramientas didácticas,
no un sustituto de los controles de identidad y autorización de producción.

Hemos creado una base sólida con JWT personalizados, pero a medida que escalamos, avanzamos hacia un modelo de identidad basado en estándares. Adoptar un IdP como Entra o Keycloak nos permite delegar la emisión, validación y gestión del ciclo de vida de los tokens en una plataforma confiable, lo que nos libera para centrarnos en la lógica de la aplicación y la experiencia del usuario.

Para ello, tenemos un capítulo más [avanzado sobre Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Comprueba lo que has aprendido

1. ¿Cuál es la diferencia entre autenticación y autorización?
2. ¿Tener un token significa que quien llama puede invocar todas las herramientas?

La autenticación establece quién es quien llama. La autorización determina qué
puede hacer esa persona. Comprueba la autorización para cada herramienta; un token por sí solo no
concede acceso a todas las operaciones.

## Qué sigue

- Siguiente: [OAuth para MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  seguido de [seguridad de Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opcional: [Configurar otros hosts MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->